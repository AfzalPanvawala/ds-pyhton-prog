# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 20:58:06 2026

@author: afzal
"""

# h2) Binary Search First Price >= 50000
price=[20000,30000,40000,50000,60000]
ta=50000

low=0
high=len(price)-1


while low<=high:
    mid=(low+high)//2
    
    if price[mid]<ta:
        low=mid+1
    else:
        high=mid-1
print("first price ",price[low])