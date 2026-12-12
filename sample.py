# l=[1,2,3,4,5,4,6,2,7,8]
# u=set(l)
# print(f"used set : {u}")
# k=list(dict.fromkeys(l))
# print(f"used dict.fromkeys : {k}")

## NQT max in the sxliding window in the givenn size

# arr=[1,3,-1,-3,5,3,6,7]
# k=3
# arr3=[]
# ans=[]
# for i in range(len(arr)-k+1):
#     while len(arr3)<k:
#         arr3.append(arr[i+len(arr3)])
#     ans.append(max(arr3))
#     print(f" ans3 block : {arr3}")
#     print(f" ans block : {ans}")

#     arr3.clear()

# print(f"\n\n\n {ans}")


#using Counter
# from collections import Counter
# print(dict(Counter(arr)))

## 2 sum

# arr=[2,5,7,8,9,4,1]
# k=9
# ans=[]
# for i in range(len(arr)-1):
#     j=i+1
#     while j<len(arr):
#         if arr[i]+arr[j]==k:
#             ans.append([arr[i],arr[j]])
#         j+=1

# print(ans)
     

# check prime (OPTIMIZED)
# import math
# count=0
# n=int(input("enter number : "))
# for i in range(2,int(math.floor(n**0.5)+1)):
#     if n%i==0:
#         count+=1
#         break

# if count>=1 :
#         print(" Not Prime")
# else:
#     print("Prime Number")



## minimum swaps req for contigous numbers



#for putting all 1's  2gether
# to kknow how many 1's and 0's are there

t=([1,2],3)
t[0].append(4)    
print(t)



