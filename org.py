import os
import shutil

path = input('Enter the path: ')

files = os.listdir(path)


for file in files:
    filename, extenstion = os.path.splitext(file)
    extenstion = extenstion[1:]

    if os.path.exists(path+'/'+extenstion):
        shutil.move(path+'/'+file,path+'/'+extenstion+'/'+file)
    else:
        os.makedirs(path+'/'+extenstion)
        shutil.move(path+'/'+file,path+'/'+extenstion+'/'+file)
        