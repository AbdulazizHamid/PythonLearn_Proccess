import os 
#print(os.path.join('user','user name','user age')) used to work on multiple OSs
os.getcwd()
# os.chdir('C:This folder does not exist')
#os.makedirs('C:\\User\\User_Name\\UserAge')look in the SSD you will find it created
print(os.path.abspath('C:\\User\\User_Name\\UserAge'))#returns the string of the path
print(os.path.isabs('C:\\User\\User_Name\\UserAge'))#returns True if absolute

CalcFilePath = 'C:\\User\\User_Name\\UserAge'
# print(CalcFilePath.split('\\'))
print(CalcFilePath.split(os.path.sep))#this is better cuz it works on all OS
print('The size of files in path:',os.path.getsize('C:\\Users\\azooz\\Documents\\EldenRing_Fix_Backup'))
# Returns size (bytes) of file in path 
print(os.listdir('C:\\Users\\azooz\\Documents\\EldenRing_Fix_Backup'))
print(os.path.exists('F:\\'))