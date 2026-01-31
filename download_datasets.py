# import kagglehub

# # Download latest version
# lfw_path = kagglehub.dataset_download("jessicali9530/lfw-dataset")

# print("Path to dataset files:", lfw_path)

# vctk_path = kagglehub.dataset_download("pratt3000/vctk-corpus")

# print("Path to dataset files:", vctk_path)
import kagglehub
import shutil
import os

def download_and_move_dataset(dataset_handle, folder_name):
    """
    Downloads a dataset via kagglehub and moves it to the local working directory.
    """
    # Define the local destination path
    destination_path = os.path.join(os.getcwd(), folder_name)

    # Check if the folder already exists to avoid re-downloading/overwriting
    if os.path.exists(destination_path):
        print(f"Dataset already exists at: {destination_path}")
        return destination_path

    print(f"Downloading {dataset_handle}...")
    # Download (this goes to ~/.cache/kagglehub first)
    cached_path = kagglehub.dataset_download(dataset_handle)

    print(f"Moving files from cache to {folder_name}...")
    # Move the files to the working directory
    shutil.move(cached_path, destination_path)
    
    print(f"Successfully moved to: {destination_path}")
    return destination_path

# --- Main Execution Function---

def download():

    # 1. Download LFW Dataset
    lfw_path = download_and_move_dataset(
        dataset_handle="jessicali9530/lfw-dataset", 
        folder_name="lfw_dataset"
    )

    print("-" * 30)

    # 2. Download VCTK Corpus
    vctk_path = download_and_move_dataset(
        dataset_handle="pratt3000/vctk-corpus", 
        folder_name="vctk_corpus"
    )

    print("-" * 30)
    print("All downloads complete.")
    print(f"LFW Location:  {lfw_path}")
    print(f"VCTK Location: {vctk_path}")