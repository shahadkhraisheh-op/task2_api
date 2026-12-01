import requests
import sys

apiUrl="https://jsonplaceholder.typicode.com/posts"

def list_posts():
   response=requests.get(apiUrl,timeout=10)
   response.raise_for_status()
   data=response.json()
   firstFiveData=data[:5]
  
   return len(data),firstFiveData


def get_post(id):   
  response=requests.get(f"{apiUrl}/{id}",timeout=10)
  response.raise_for_status()
  return response.json()

def create_post(title,body,userId):
    data={
        "title":title,
        "body":body,
        "userId":userId
    }
    response=requests.post(apiUrl,json=data,timeout=10)
    response.raise_for_status()
    return response.json()

def delete_post(id):
    response=requests.delete(f"{apiUrl}/{id}",timeout=10)
    response.raise_for_status()
    
    return response.status_code

def main():
    quit=False
    while(not quit):
       print("type one of the request method \ GET \ POST \ DELETE \ Q for quit")
       choosenRequst=input().strip().upper()
       match choosenRequst:
           case "GET":
               print("Post id (press Enter for all posts):")
               id=input().strip()
               if not id:
                   data=list_posts()
               else:
                   data=get_post(id)
                       
           case "POST":
                print("enter the title")
                title=input().strip()
                print("enter the body")
                body=input().strip()
                print=("enter the user id")
                userId=input().strip()
                create_post(title,body,userId) 

           case "DELETE":
              id=input("Post id to delete")
              delete_post(id)

           case "Q":
               quit=True
               print("Bye!")
               break
           case _:
               print("lease type GET, POST or DELETE")
               
               


if __name__ == "__main__":
    sys.exit(main())
                  
                   
               

