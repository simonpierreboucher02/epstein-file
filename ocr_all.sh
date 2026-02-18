#!/bin/bash
# OCR all PDF documents and extract text
# Uses pdftotext first, falls back to ocrmypdf+tesseract for scanned docs

DOCS_DIR="/Users/simon-pierreboucher/Desktop/epstein-file/documents"
OUTPUT_DIR="/Users/simon-pierreboucher/Desktop/epstein-file/ocr-output"
mkdir -p "$OUTPUT_DIR"

count=0
total=$(find "$DOCS_DIR" -name "*.pdf" | wc -l | tr -d ' ')

find "$DOCS_DIR" -name "*.pdf" | sort | while IFS= read -r pdf; do
    count=$((count + 1))
    filename=$(basename "$pdf" .pdf)
    # Sanitize filename
    safe_name=$(echo "$filename" | sed 's/[^a-zA-Z0-9._-]/_/g' | sed 's/__*/_/g')
    outfile="$OUTPUT_DIR/${safe_name}.txt"

    echo "[$count/$total] Processing: $filename"

    # Try pdftotext first (fast, works for PDFs with embedded text)
    pdftotext "$pdf" "$outfile" 2>/dev/null

    # Check if we got meaningful text (more than 100 chars)
    char_count=$(wc -c < "$outfile" 2>/dev/null || echo "0")

    if [ "$char_count" -lt 100 ]; then
        echo "  -> Low text content ($char_count chars), running OCR with tesseract..."
        # Use ocrmypdf to create a searchable PDF, then extract text
        temp_ocr="/tmp/ocr_temp_${safe_name}.pdf"
        ocrmypdf --skip-text --tesseract-timeout 300 --output-type pdf "$pdf" "$temp_ocr" 2>/dev/null
        if [ -f "$temp_ocr" ]; then
            pdftotext "$temp_ocr" "$outfile" 2>/dev/null
            rm -f "$temp_ocr"
        fi
        char_count=$(wc -c < "$outfile" 2>/dev/null || echo "0")
        echo "  -> After OCR: $char_count chars"
    else
        echo "  -> Extracted $char_count chars"
    fi
done

echo ""
echo "=== OCR Complete ==="
echo "Total text files: $(ls "$OUTPUT_DIR"/*.txt 2>/dev/null | wc -l)"
echo "Total text size: $(du -sh "$OUTPUT_DIR" | cut -f1)"
