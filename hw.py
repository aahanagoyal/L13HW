import os
sd=input("Shut down computer? (Yes or No:)")
if sd=='no':
 exit()
else:
 os.system("Shutdown /s /t 1")