import deeplabcut
from pathlib import Path
import shutil
import os

#path to DeepLabCut project config file
config_path = ("/path/to/the/project/config.yaml")

#folder containing the videos to analyze
videos_folder = ("/path/to/the/videos_folder")

#destination folder
destfolder = ("/path/to/the/output_folder")
os.makedirs(destfolder, exist_ok=True)

videos = [
    '/path/to/the/videos/video1',
    '/path/to/the/videos/video2',
    '/path/to/the/videos/video3'
]


deeplabcut.analyze_videos(
    config_path,
    videos,
    save_as_csv=True,
    gputouse=0,
    destfolder=destfolder,
)

#plot trajectories
deeplabcut.plot_trajectories(
    config_path,
    videos,
    videotype=".mp4",
    destfolder=destfolder,
)

#create labeled videos
deeplabcut.create_labeled_video(
    config_path,
    videos,
    videotype=".mp4",
    destfolder=destfolder,
    pcutoff=0.4 #confidence threshold for displaying predictions
)

print("Labeled pose estimations saved in:", destfolder)

print("Trajectory plots saved in:", destfolder)
