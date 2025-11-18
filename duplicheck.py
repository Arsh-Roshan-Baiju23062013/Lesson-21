Student_data={"ID1": 
    {"NAME" : ["Sara"],
     "class" :["V"],
     "subject integration":["English, Math, Science, Arabic, French, Social Studies and PE"]},
"ID2": 
    {"NAME" : ["Daniel"],
     "class":["V"],
     "subject integration":["English, Math, Science, Arabic, French, Social Studies and PE"]},
"ID3": 
    {"NAME" : ["Sara"],
     "class":["VI"],
     "subject integration":["English, Math, Science, Arabic, French, Social Studies and PE"]},
"ID4": 
    {"NAME" : ["Daniel"],
     "class":["V"],
     "subject integration":["English, Math, Science, Arabic, French, Social Studies and PE"]},
"ID5": 
    {"NAME" : ["Johnson"],
     "class":["V"],
     "subject integration":["English, Math, Science, Arabic, French, Social Studies and PE"]}}
result={}
for key, value in Student_data.items():
    if value not in result.values():
        result[key]=value
print(result)