#!/bin/bash
# Build a JSON index from all OCR text files for the search app

OCR_DIR="/Users/simon-pierreboucher/Desktop/epstein-file/ocr-output"
OUTPUT="/Users/simon-pierreboucher/Desktop/epstein-file/app/public/documents.json"

mkdir -p "$(dirname "$OUTPUT")"

echo "[" > "$OUTPUT"
first=true

for txt in "$OCR_DIR"/*.txt; do
    [ -f "$txt" ] || continue

    filename=$(basename "$txt" .txt)

    # Create a readable title from filename
    title=$(echo "$filename" | sed 's/_/ /g' | sed 's/%23/#/g' | sed 's/%20/ /g' | sed 's/%26/\&/g' | sed 's/%27/'"'"'/g' | sed 's/%28/(/g' | sed 's/%29/)/g' | sed 's/%2C/,/g')

    # Determine category
    category="Other"
    case "$filename" in
        *FBI*) category="FBI Reports" ;;
        *Flight*|*flight*) category="Flight Logs" ;;
        *Ghislaine*|*Maxwell*) category="Maxwell Documents" ;;
        *Dershowit*|*Dershowitz*) category="Dershowitz Documents" ;;
        *Wexner*) category="Wexner Documents" ;;
        *lawsuit*|*Doe*|*giuffre*|*Giuffre*|*Araoz*|*Edwards*|*Cernovich*|*Miami*|*Katie*) category="Lawsuits" ;;
        *DOJ*|*Indictment*|*Bail*) category="DOJ & Legal" ;;
        *Plea*) category="Plea Deal" ;;
        *assets*) category="Assets" ;;
        *Black_Book*|*black_book*) category="Black Book" ;;
        *deposition*) category="Depositions" ;;
        *Notes*|*notes*) category="Notes" ;;
        *cbp*|*CBP*) category="CBP Records" ;;
        *epstein-doc*|*Epstein-Doc*) category="Court Filings" ;;
        *guardian*|*943*|*1324*) category="2024 Unsealed Documents" ;;
    esac

    # Read content and escape for JSON
    content=$(cat "$txt" 2>/dev/null)
    char_count=${#content}

    # Split into pages (roughly 3000 chars per page for search)
    page_num=0

    while [ ${#content} -gt 0 ]; do
        page_num=$((page_num + 1))
        # Take first 3000 chars as a "page"
        chunk="${content:0:3000}"
        content="${content:3000}"

        # JSON escape the chunk
        escaped_chunk=$(echo "$chunk" | python3 -c "import sys,json; print(json.dumps(sys.stdin.read())[1:-1])")

        if [ "$first" = true ]; then
            first=false
        else
            echo "," >> "$OUTPUT"
        fi

        # JSON escape the title too
        escaped_title=$(echo "$title" | python3 -c "import sys,json; print(json.dumps(sys.stdin.read().strip()))")
        escaped_filename=$(echo "$filename" | python3 -c "import sys,json; print(json.dumps(sys.stdin.read().strip()))")

        cat >> "$OUTPUT" << JSONEOF
  {
    "id": "${filename}_p${page_num}",
    "title": ${escaped_title},
    "filename": ${escaped_filename},
    "category": "$category",
    "page": $page_num,
    "totalChars": $char_count,
    "content": "$escaped_chunk"
  }
JSONEOF
    done

    echo "  Indexed: $title ($page_num pages, $char_count chars)"
done

echo "" >> "$OUTPUT"
echo "]" >> "$OUTPUT"

# Count total entries
total=$(python3 -c "import json; data=json.load(open('$OUTPUT')); print(len(data))")
echo ""
echo "=== Index Built ==="
echo "Total entries: $total"
echo "Output: $OUTPUT"
echo "Size: $(du -h "$OUTPUT" | cut -f1)"
