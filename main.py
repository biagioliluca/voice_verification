import os, explore_data, subjects_extraction


lfw_path = os.path.join(os.getcwd(), 'lfw_dataset')
vctk_path = os.path.join(os.getcwd(), 'vctk_corpus')

# explore dat from both dataset and consistent mapping
lfw_ids, vctk_ids = explore_data.explore(lfw_path, vctk_path)
ids_mapping = subjects_extraction.extract_and_match_subjects(lfw_path, vctk_ids)







