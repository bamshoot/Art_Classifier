import glob
import os
import pandas as pd
import re

csv_file = './Artworks/artists.csv'

artist_list = pd.read_csv(csv_file).set_index('name')
print(artist_list)

path = os.getcwd()
image_list = sorted(glob.glob(path + "/Artworks/resized/resized/*.jpg"))

name_pattern = re.compile(r'(?<=resized\/resized\/).*?(?=\d)')
image_pattern = re.compile(r'(?<=resized\/resized\/).*?(?<=.jpg)')
index_pattern = re.compile(r'(\d+)')

labels = []

for img in image_list:
        img_name = re.findall(name_pattern, img)[0][:-1]
        file_name = re.findall(image_pattern, img)[0]
        img_id = artist_list.loc[img_name.replace("_", " "), 'id']
        img_index = int(re.findall(index_pattern, img)[0])

        labels.append((img, file_name, img_name, img_id, img_index))

labels = pd.DataFrame(labels, columns=['file_path', 'file_name', 'img_name', 'img_id', 'img_index'])
labels = labels.sort_values(by=['file_path']).reset_index(drop=True).reset_index().rename(columns={"level_0":'order'})
print(labels)
labels.to_csv('./Artworks/labels.csv', index=False)