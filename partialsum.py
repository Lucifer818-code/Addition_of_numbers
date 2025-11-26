def partial_sum(nums,out,index):
    total=0
    for n in nums:
        total+=n
    out[index]=total