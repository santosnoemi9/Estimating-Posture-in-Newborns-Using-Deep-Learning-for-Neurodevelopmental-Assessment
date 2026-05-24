#Python libraries
import cv2 
import numpy as np 
import deeplabcut as dlc           # DeepLabCut
import os                          
import shutil                      
from pathlib import Path           


project_name = 'basName'  #base nombre of the new DLC project
experimenter_name = 'expName'          #name eof the new experimenter (must match the original labels)
new_project_path = '/path/of/the/project'

#--------------------------------------------------------------
#ruta del video
temp_video_path = '/path/of/the/video'


#-----------------------------------------------------------
#creando el proyecto DLC
# Llama a la función para crear el nuevo proyecto DLC. Esto genera un config.yaml limpio con rutas de Linux.
print("lets create a new DLC project")
config_path_new = dlc.create_new_project(
    project_name,                  
    experimenter_name,             
    [temp_video_path],               
    copy_videos=True,             
    multianimal=False,            
)

#path of the config.yaml
print(f"Proyect created: {config_path_new}")
