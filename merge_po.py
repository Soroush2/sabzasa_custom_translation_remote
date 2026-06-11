import os
import re
from pathlib import Path

# A standard Odoo PO header
MASTER_HEADER = r"""# Translation of Odoo Server.
# This file contains the translation of the following modules:
# 	* custom_translation_override
#
msgid ""
msgstr ""
"Project-Id-Version: Odoo Server 19.0\n"
"Report-Msgid-Bugs-To: \n"
"POT-Creation-Date: 2026-06-03 00:00+0000\n"
"PO-Revision-Date: 2026-06-03 00:00+0000\n"
"Language-Team: \n"
"MIME-Version: 1.0\n"
"Content-Type: text/plain; charset=UTF-8\n"
"Content-Transfer-Encoding: \n"
"Plural-Forms: nplurals=1; plural=0;\n"
"Language: fa\n"

"""

def merge_translations():
    base_dir = Path(__file__).parent.resolve()
    i18n_dir = base_dir / 'i18n'
    output_file = base_dir / 'i18n' / 'fa.po'
    
    # Ensure root i18n dir exists
    i18n_dir.mkdir(exist_ok=True)

    sub_po_files = list(i18n_dir.rglob('*.po'))
    
    # Remove the output file from the list if it already exists in the scan
    sub_po_files = [f for f in sub_po_files if f.resolve() != output_file.resolve()]

    if not sub_po_files:
        print("⚠️ No .po fragments found to merge.")
        return

    merged_blocks = []

    for file_path in sub_po_files:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Normalize line endings and fix non-breaking spaces
        content = content.replace('\r\n', '\n').replace('\xa0', ' ')

        # Split into blocks separated by blank lines
        blocks = re.split(r'\n\s*\n', content)

        for block in blocks:
            block = block.strip()
            if not block:
                continue
            
            # Skip header blocks (any block defining the empty msgid "")
            if re.search(r'^msgid\s+""\s*\nmsgstr', block, re.MULTILINE):
                continue
                
            merged_blocks.append(block)

    # Write the perfectly structured file
    with open(output_file, 'w', encoding='utf-8') as out:
        out.write(MASTER_HEADER)
        # Join all valid blocks with exactly two newlines
        out.write('\n\n'.join(merged_blocks))
        out.write('\n') # Final trailing newline

    print(f"✅ Successfully merged {len(sub_po_files)} files into {len(merged_blocks)} translation blocks.")
    print(f"📄 Output saved to: {output_file.relative_to(base_dir)}")

if __name__ == "__main__":
    merge_translations()
