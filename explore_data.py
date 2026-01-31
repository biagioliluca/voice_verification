import os

def explore(lfw_path, vctk_path):
    # Function to extract subject IDs from dataset paths
    def get_subject_ids(dataset_path, is_vctk=False):
        subject_ids = set()
        if os.path.isdir(dataset_path):
            if is_vctk:
                # For VCTK, subject IDs are files starting with 'p'
                for root, dirs, files in os.walk(dataset_path):
                    for file_name in files:
                        if file_name.startswith('p'):
                             # Extract the subject ID (e.g., 'p234' from 'p234_001.txt')
                            subject_id = file_name.split('_')[0]
                            subject_ids.add(subject_id)
            else:
                # For LFW, assuming subject IDs are directory names
                for root, dirs, files in os.walk(dataset_path):
                    for dir_name in dirs:
                        subject_ids.add(dir_name)
        return subject_ids

    # Get subject IDs from both datasets
    lfw_subjects = get_subject_ids(lfw_path)
    vctk_subjects = get_subject_ids(vctk_path, is_vctk=True)


    # Find common subject IDs
    common_subjects = lfw_subjects.intersection(vctk_subjects)

    # Count the number of common subjects
    num_common_subjects = len(common_subjects)

    print(f"Number of individuals in LFW dataset: {len(lfw_subjects)}")
    print(f"Number of individuals in VCTK dataset: {len(vctk_subjects)}")
    print(f"All VCTK subjects: {vctk_subjects}")

    return lfw_subjects, vctk_subjects