"""
This code assumes that there is already a directory where all 
the frames have been loaded and that the training, validation, 
and test video sets have already been split. 
Here, the frames are separated into training and validation sets, 
removing the random shuffling previously performed by DLC."""

import os
import math
from pathlib import Path
import pandas as pd
import yaml
import deeplabcut


#path to DeepLabCut config file
config_path = '/path/to/the/project/config.yaml'

#path to the unified CSV file containing labeled data
unified_csv = '/path/to/the/project/CollectedData_user.csv'

#list of videos reserved for validation these videos will be excluded from training
videos_for_validation = ['video1', 'video2', 'video3']

#Convert CSV to H5 format
deeplabcut.convertcsv2h5(
    config_path,
    scorer='user'
)
#H5 file path
h5_path = unified_csv.replace('.csv', '.h5')
df_h5 = pd.read_hdf(h5_path)

#list of all image indices
all_images = list(df_h5.index)

#train/validation indices
train_indices = []
val_indices = []

#iterate through all labeled images
for i, idx in enumerate(all_images):
    frame_name = idx[2]
    video_num = frame_name.split('_')[0]
    if video_num in videos_for_validation:
        val_indices.append(i)

    else:
        train_indices.append(i)

#compute split statistics
total = len(all_images)

perc_train = len(train_indices) / total
perc_val = len(val_indices) / total

print(f"\nSplit results:")
print(f"Validation Videos: {videos_for_validation}")
print(f"TOTAL: {total} images")

print(
    f"Train: {len(train_indices)} "
    f"({perc_train*100:.2f}%)"
)

print(
    f"Validation: {len(val_indices)} "
    f"({perc_val*100:.2f}%)"
)

#Ccreate DLC training dataset
deeplabcut.create_training_dataset(
    config_path, 
    num_shuffles=1, #number of dataset shuffles
    trainIndices=[train_indices], #training image indices
    testIndices=[val_indices], #validation image indices
    engine=deeplabcut.Engine.PYTORCH #use PyTorch engine
)
#configure optimizer and batch size
model_folder = os.path.join(
    os.path.dirname(config_path),
    'dlc-models-pytorch'
)

#search for pytorch_config.yaml
for root, _, files in os.walk(model_folder):

    if 'pytorch_config.yaml' in files:
        p_path = os.path.join(
            root,
            'pytorch_config.yaml'
        )
        #load PyTorch configuration
        with open(p_path, 'r') as f:
            p_cfg = yaml.safe_load(f)

        #update training hyperparameters
        p_cfg.update({
            'optimizer': 'adamw',
            'lr': 1e-4,
            'batch_size': 16,
            'weight_decay': 0.01
        })

        #save updated configuration
        with open(p_path, 'w') as f:
            yaml.safe_dump(
                p_cfg,
                f,
                sort_keys=False
            )

#train network
deeplabcut.train_network(
    config_path,
    shuffle=1,
    epochs=50
)