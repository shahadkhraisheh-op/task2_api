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
       print("type one of the request method / GET / POST / DELETE / Q for quit")
       choosenRequst=input().strip().upper()
       match choosenRequst:
           case "GET":
               print("Post id (press Enter for all posts):")
               id=input().strip()
               if not id:
                   total,data=list_posts()
                   print(f"Total posts: {total} . The first five posts are:")
                   for post in data:
                       print(f" - {post['title']}")
               if id.isdigit() and 1 <= int(id) <= 100:
                   data=get_post(id)
                   print(data)
               else:
                   print(f"Invalid post {id}. Please enter a number between 1 and 100.")
           case "POST":
               while True:
                 title = input("Title: ").strip()

                 if not title:
                  print("  title can't be empty")
                 else:
                   break
               while True:
                 body = input("Body: ").strip()
                 if not body:
                  print("  body can't be empty")
                 else:
                   break

               while True:
                 userId = input("User id: ").strip()

                 if not userId.isdigit() or int(userId) <= 100:
                   print("user id must be a whole number above 100 ")
                 else:
                  userId = int(userId)
                 break

               data = create_post(title, body, userId)
 
               print(f"Created post {data['id']} (status 201).")
               print(f"Post {data['id']} by user {data['userId']}")
               print(f"Title: {data['title']}{data['body']}{data['userId']}")
           case "DELETE":
              while True:
                id=input("Post id to delete").strip()
                if not id.isdigit() or int(id) <= 0:
                   print("post id must be a whole number above 0")
                else:   
                  break
              delete_post(id)
              print(f"Deleted post {id} (status 200).")
              print("Note: JSONPlaceholder only pretends. GET it again and it's still there.")
           case "Q":
               quit=True
               print("Bye!")
               break
           case _:
               print("lease type GET, POST or DELETE")
               
               


if __name__ == "__main__":
    sys.exit(main())
                  
                   
               

