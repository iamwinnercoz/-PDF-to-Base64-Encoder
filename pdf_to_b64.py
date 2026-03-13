import base64
import sys
import os

def pdf_to_base64(input_path, output_path=None):
    """
    Converts a PDF file to a Base64 encoded string.
    
    Args:
        input_path (str): Path to the input PDF file.
        output_path (str, optional): Path to save the Base64 string. 
                                     If None, prints to stdout.
    """
    if not os.path.exists(input_path):
        print(f"[-] Error: File '{input_path}' not found.")
        return

    try:
        with open(input_path, "rb") as pdf_file:
            # Read PDF as binary
            encoded_string = base64.b64encode(pdf_file.read()).decode("utf-8")
            
            if output_path:
                with open(output_path, "w") as out_file:
                    out_file.write(encoded_string)
                print(f"[+] Success: Base64 string saved to '{output_path}'")
            else:
                print("[+] Base64 Encoded PDF:")
                print("-" * 40)
                print(encoded_string)
                print("-" * 40)
                
    except Exception as e:
        print(f"[-] Error during conversion: {str(e)}")

if __name__ == "__main__":
    print("--- PDF to Base64 Encoder ---")
    
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_b64.py <input_pdf> [output_txt]")
        sys.exit(1)
        
    input_pdf = sys.argv[1]
    output_txt = sys.argv[2] if len(sys.argv) > 2 else None
    
    pdf_to_base64(input_pdf, output_txt)
