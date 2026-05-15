import os
FILE_NAME="mytasks.txt"
def load_task():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME,"r",encoding="utf-8")as f:
        return [line.strip() for line in f if line.strip()]
def save_task(tasks):
    with open(FILE_NAME,"w",encoding="utf-8")as f:
        for task in tasks :
            f.write(task + '\n')
def shwe_task(tasks):
    if not tasks:
        print("---notheng task---")
    else:
        for i ,task in enumerate(tasks,1):
            
            print(f" [{i}. {task}]",end=" ")
            
def add_task(tasks):
    now_task=input("enter the task : ")
    tasks.append(now_task)
    print("down".center(8,'#'))
def delete_task(tasks):
    if not tasks:
        print("---notheng task---")
        return
    shwe_task
    try:
        num=int(input("enter the number task :"))
        if  1<=num<=len(tasks):
            removsd=tasks.pop(num-1)
            print(f"حذفت '{removsd}'")
            print("down".center(8,'#'))
        else:
            print("number fild ")
    except ValueError:
        print("plese enter true the number")
def main():
    tasks=load_task()

    while True:
        chocie=input("\n1.show : \n2.add : \n3.delete : ")
        if chocie=='1':
            shwe_task(tasks)
        elif chocie=='2':
            add_task(tasks)
            save_task(tasks)
        elif chocie=='3':
            delete_task(tasks)
            save_task(tasks)
        elif chocie == '4':
            save_task(tasks)
            print("مع السلامة")
            break   
        else:
            print("plese enter true number!!!!!!!! ")
if __name__=="__main__":
    main()