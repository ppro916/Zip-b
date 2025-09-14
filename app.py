import os
import zipfile
import time
from tqdm import tqdm

def create_zip_with_progress(source_dir, output_zip):
    # सर्व फाइल्सची यादी तयार करा
    all_files = []
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            full_path = os.path.join(root, file)
            all_files.append(full_path)
    
    # एकूण फाइल्सची संख्या
    total_files = len(all_files)
    
    # प्रोग्रेस बार सुरू करा
    with tqdm(total=total_files, unit="file") as pbar:
        with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
            start_time = time.time()
            
            for file in all_files:
                # फाइल ZIP मध्ये जोडा
                arcname = os.path.relpath(file, source_dir)
                zipf.write(file, arcname)
                
                # प्रोग्रेस बार अपडेट करा
                pbar.update(1)
                
                # अंदाजे वेळ काढा
                elapsed_time = time.time() - start_time
                files_done = pbar.n
                if files_done > 0:
                    time_per_file = elapsed_time / files_done
                    remaining_files = total_files - files_done
                    estimated_time = time_per_file * remaining_files
                    
                    # प्रोग्रेस बारचे description सेट करा
                    pbar.set_description(
                        f"एकूण फाइल्स: {total_files} | "
                        f"वेळ: {elapsed_time:.1f}s | "
                        f"अंदाजे उर्वरित: {estimated_time:.1f}s"
                    )

if __name__ == "__main__":
    # सध्याची डिरेक्टरी आणि आउटपुट फाइल नाव
    current_directory = os.getcwd()
    output_filename = "my_backup.zip"
    
    print("ZIP फाइल तयार करीत आहे...")
    create_zip_with_progress(current_directory, output_filename)
    print(f"✅ ZIP फाइल तयार झाली: {output_filename}")
