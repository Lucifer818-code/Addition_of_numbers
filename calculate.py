import threading
from partialsum import*
def calculate_sum(numbers):
    if len(numbers)==0:
        return 0
    mid=len(numbers)//2
    left=numbers[:mid]
    right=numbers[mid:]

    result=[0,0]
    t1=threading.Thread(target=partial_sum,args=(left,result,0))
    t2=threading.Thread(target=partial_sum,args=(right,result,1))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

    return result[0]+result[1]
