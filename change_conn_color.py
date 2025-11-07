import subprocess
import re
import os


COLOR = "023e8a"


def pdf_to_svg_to_colored_pdf(input_pdf, output_pdf, new_color_hex):
    temp_svg = "temp_conn.svg"
    
    inkscape_path = r"C:\Program Files\Inkscape\bin\inkscape.exe"
    
    try:
        print("1. PDF → SVG...")
        subprocess.run([
            inkscape_path,
            input_pdf,
            "--export-filename=" + temp_svg,
            "--export-type=svg"
        ], check=True)
        
        print("2. Changement de couleur...")
        with open(temp_svg, 'r', encoding='utf-8') as f:
            svg_content = f.read()
        
        svg_content = re.sub(r'fill="[^"]*"', f'fill="#{new_color_hex}"', svg_content)
        svg_content = re.sub(r'stroke="[^"]*"', f'stroke="#{new_color_hex}"', svg_content)
        svg_content = re.sub(r'fill:#[0-9a-fA-F]{6}', f'fill:#{new_color_hex}', svg_content)
        svg_content = re.sub(r'stroke:#[0-9a-fA-F]{6}', f'stroke:#{new_color_hex}', svg_content)
        
        with open(temp_svg, 'w', encoding='utf-8') as f:
            f.write(svg_content)
        
        print("3. SVG → PDF...")
        subprocess.run([
            inkscape_path,
            temp_svg,
            "--export-filename=" + output_pdf,
            "--export-type=pdf"
        ], check=True)
        
        os.remove(temp_svg)
        print(f"Terminé ! {output_pdf} créé avec la couleur #{new_color_hex}")
        
    except subprocess.CalledProcessError as e:
        print(f"Erreur: {e}")
    except Exception as e:
        print(f"Erreur: {e}")

if __name__ == "__main__":
    pdf_to_svg_to_colored_pdf("conn.pdf", "new_conn.pdf", COLOR)