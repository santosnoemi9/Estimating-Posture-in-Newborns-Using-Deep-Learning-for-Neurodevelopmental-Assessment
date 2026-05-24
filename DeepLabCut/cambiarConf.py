import deeplabcut as dlc
import os
import shutil
from pathlib import Path
import yaml

#root directory of the DeepLabCut project
PROJECT_ROOT = ('/path/to/the/project_root')

#path to the DeepLabCut config file
config_path_new = ('/path/to/the/project/config.yaml')

#name of the experimenter/scorer
experimenter_name = 'user'

#list of body parts
body_parts = [
    'Neck',
    'RShoulder',
    'RElbow',
    'RWrist',
    'LShoulder',
    'RHip',
    'RKnee',
    'RAnkle',
    'LHip',
    'LKnee',
    'LAnkle',
    'LElbow',
    'LWrist'
]

#skeleton connections
skeleton = [
    # Right arm
    ['Neck', 'RShoulder'],
    ['RShoulder', 'RElbow'],
    ['RElbow', 'RWrist'],
    # Left arm
    ['Neck', 'LShoulder'],
    ['LShoulder', 'LElbow'],
    ['LElbow', 'LWrist'],
    # Right leg
    ['Neck', 'RHip'],
    ['RHip', 'RKnee'],
    ['RKnee', 'RAnkle'],
    # Left leg
    ['Neck', 'LHip'],
    ['LHip', 'LKnee'],
    ['LKnee', 'LAnkle'],
]


source_folder = (
    '/path/to/the/source_folder'
)
destination_folder = (
    '/path/to/the/destination_folder'
)

if not os.path.exists(destination_folder):

    print("Destination folder not found.")

else:

    print("Destination folder found.")


for file in os.listdir(source_folder):
    source_file = os.path.join(
        source_folder,
        file
    )
    if os.path.isfile(source_file):
        destination_file = os.path.join(
            destination_folder,
            file
        )
        shutil.copy(
            source_file,
            destination_file
        )
        print(
            f"File {file} copied to "
            f"{destination_folder}"
        )

#load config.yaml
with open(config_path_new, 'r') as f:
    cfg = yaml.safe_load(f)

#update body parts
cfg['bodyparts'] = body_parts
print("Body parts updated.")

#update skeleton structure
cfg['skeleton'] = skeleton
print("Skeleton updated.")

#save updated configuration
with open(config_path_new, 'w') as f:
    yaml.safe_dump(cfg, f)

print("config.yaml updated successfully.")

# Convert DLC CSV annotations into H5 format
dlc.convertcsv2h5(
    config_path_new,
    scorer=experimenter_name
)

