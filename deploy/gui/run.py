import os


process = int(input("""
If you want to run application type => 1
If you want to show database   type => 2
==>> """)) 

if process == 1 :
    os.system("streamlit run deploy\gui\login_register_app.py")
else:
    os.system(r"streamlit run deploy\gui\view_dataase.py")
    
    
