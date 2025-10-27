import requests
import json
import time
import threading

def download_as_file(file_path,url):
    r = requests.get(url)
    data = r.json()
    
    with open(file_path,'w') as f:
        json.dump(data,f,indent=4)
    
    print('sending ...')
    time.sleep(2)
    print('sent')
    
urls_pattern = [
    ('posts.json','https://dummyjson.com/posts',),
    ('comments.json','https://dummyjson.com/comments',)
]


threads = []

for info in urls_pattern:
    thread = threading.Thread(target=download_as_file,args = (info[0],info[1]))
    threads.append(thread)
    thread.start()
    
    
    
for t in threads:
    t.join()
    

