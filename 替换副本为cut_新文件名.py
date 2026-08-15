import os

# Replace with the actual directory where your excel files are stored
directory = 'C:/Users/11/AppData/Local/CarlaUE4/Saved'

# Iterate over the files in the directory
for filename in os.listdir(directory):
    # Check if '副本' is in the filename
    if '副本' in filename:
        # Construct the new filename by replacing '副本' with 'cut' and removing any extra spaces
        new_filename = filename.replace(' - 副本', '_cut')
        # Rename the file
        os.rename(os.path.join(directory, filename), os.path.join(directory, new_filename))

# Print a message when done
print("File renaming completed.")
