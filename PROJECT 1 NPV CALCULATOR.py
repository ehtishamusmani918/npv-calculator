#!/usr/bin/env python
# coding: utf-8

# In[10]:


# enter values manually
c0 = float(input("Enter first cash flow: "))
c1 = float(input("Enter second cash flow: "))
c2 = float(input("Enter third cash flow: "))
c3 = float(input("Enter fourth cash flow: "))

# discount rate
r = float(input("Enter discount rate: "))

# -------- NPV --------
npv = c0 + c1/(1+r) + c2/(1+r)**2 + c3/(1+r)**3

print("NPV is:", npv)

# -------- Comment --------
if npv > 0:
    print("Project is GOOD (Profitable)")
elif npv == 0:
    print("Project is MODERATE (Break-even)")
else:
    print("Project is BAD (Loss)")

# -------- Payback Calculation --------
total = c0

if total >= 0:
    print("Payback period is: 0 years")

else:
    total += c1
    if total >= 0:
        print("Payback period is: 1 year")
    
    else:
        total += c2
        if total >= 0:
            print("Payback period is: 2 years")
        
        else:
            total += c3
            if total >= 0:
                print("Payback period is: 3 years")
            else:
                print("Payback not achieved")
                


# In[ ]:





# In[ ]:




