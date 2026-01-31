# lets extract and match the subjects from both the datasets to match the lfw pipeline with the vctk
import os

def extract_and_match_subjects(lfw_path, vctk_ids):   

    extracted_lfw_subjects = extract_lfw_subjects(lfw_path)
    data_map = sort_and_map_vctk_to_lfw_subj(extracted_lfw_subjects, vctk_ids)

    return data_map



def extract_lfw_subjects(lfw_path):
    # List to store individuals with more than one picture
    individuals_with_multiple_pictures_list = []

    # Walk through the LFW dataset directory
    if os.path.isdir(lfw_path):
        for root, dirs, files in os.walk(lfw_path):
            # Check if the current path is a subject directory (not the root or subdirectories within a subject)
            # This assumes subject directories are directly under the lfw_path
            if root != lfw_path:
                # Count the number of files in the current directory
                num_files = len([f for f in os.listdir(root) if os.path.isfile(os.path.join(root, f))])
                # If the number of files is greater than 1, add the directory name (subject ID) to the list
                if num_files > 1:
                    individuals_with_multiple_pictures_list.append(os.path.basename(root))

    # Take the first 112 individuals if there are more than 109
    if len(individuals_with_multiple_pictures_list) > 109:
        selected_individuals = individuals_with_multiple_pictures_list[:109]
    else:
        selected_individuals = individuals_with_multiple_pictures_list

    print(f"Number of individuals in LFW dataset with more than one picture: {len(individuals_with_multiple_pictures_list)}")
    print(f"Selected {len(selected_individuals)} individuals with more than one picture:")
    print(selected_individuals)

    return selected_individuals

def sort_and_map_vctk_to_lfw_subj(selected_individuals, vctk_subjects):
    # Assuming selected_individuals contains the list of 109 LFW individuals
    # And vctk_subjects contains the set of VCTK subject IDs (excluding non-subject entries)

    # Convert vctk_subjects set to a list and sort it to ensure consistent mapping
    vctk_subjects_list = sorted([subject for subject in vctk_subjects if subject.startswith('p')])

    # Check if the number of selected LFW individuals matches the number of VCTK individuals
    if len(selected_individuals) == len(vctk_subjects_list):
        # Create a dictionary mapping LFW individuals to VCTK individuals
        person_mapping = dict(zip(selected_individuals, vctk_subjects_list))
        print("Mapping created successfully:")
        print(person_mapping)
    else:
        print("The number of selected LFW individuals does not match the number of VCTK individuals.")
        print(f"Number of selected LFW individuals: {len(selected_individuals)}")
        print(f"Number of VCTK individuals: {len(vctk_subjects_list)}")

    return person_mapping