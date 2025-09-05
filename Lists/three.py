list1=["Sandals","Jeans","Shoes","T-Shirts","Pants"]
list2=["Shoes","T-Shirts","Frocks","Cutlery","Bottles","Bags"]
merge=list(set(list1).union(set(list2)))
merge.sort()
print("Merged list:",merge)