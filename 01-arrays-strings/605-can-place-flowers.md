# 605. can place flowers easy array/string

## Accepted code (language: python3)
    class Solution:
        def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
            if n==0:
                return True

            for i in range(len(flowerbed)):
                if flowerbed[i]==0:
                    left=(i==0 or flowerbed[i-1]==0)
                    right=(i==len(flowerbed)-1 or flowerbed[i+1]==0)
                
                    if left and right:
                        flowerbed[i]=1
                        n-=1
                    
                        if n==0:
                            return True
        
            return False

## Proof of acceptance ![view submission](..\proofs\605-can-place-flowers.png)

## General intuitive explanation:

The question says there is a flowerbed containing some plants and there is a rule if we want to add extra plants in the place which is we can't plant two plants adjecently. and lets say we are given n number of additional plants to plant and it asks us to check whether we can plant the given number of plants in the avialable place with out violating the rule. if its possible the algorithm returns true if its impossible to do that the algorithm returns false.

So to do that we must go through all the given spaces in the flowerbed and check if the place is empty or taken which is represented by 0 and 1 respectively. so after that if we get 0 which indicates free space we need to check the places before and after it(if they are 0 or free spaces) because we can only plant in that place if their are no plants before and after it. if the condition becomes true, we can plant in that place so we can change it from 0 to 1. and subtract 1 from the value n because we already planted one of the plants from the given number of plants. and if we finish planting all the trees this way by checking all the available spots, n will be 0, that means we succeeded in planting all the given plants. So finally it returns true else (if we can't make n 0) that means it returns false.

## Complexity analysis

**Time complexity**

let m be the length of the list flowerbed 
step1: starting from the initial condition
       if n == 0:
          return True
       this is O(1) operation
Step 2: The for loop operation
        for i in range(len(flowerbed)):
        this runs m times becuase it goes through every value of flowerbed.
        so this will be O(m)
step3: each operation inside the for loop
       checking if the current vlaue is 0: O(1)
       checking the previous and next values O(1)
       changing the current value if both sides are 0: O(1)
       subtracting 1 from the value of n and finally checking if n become 0: O(1)
       So, each operation is only one times so it will be O(1)

Therefor combining all orders T(m)=O(m)*O(1)

                              T(m)=O(m)

**Space complexity**

- i stores the current index.
- left stores a Boolean value.
- right stores a Boolean value.
- n is updated as we plant flowers.
All these variables require a fixed amount of memory.

We also modify the original flowerbed array instead of creating another array.

Therefore, we don't need additional memory that grows with the input size.

So, space complexity will be : O(1)

## Edge cases

1. All plots are occupied (no empty spaces).
    flowerbed = [1, 0, 1]
    n = 1
    Output: False: all the valid places are taken

2. Empty plots exist, but none can be used without violating the adjacent-flower rule.
    flowerbed = [1, 0, 0, 1]
    n = 1
    Output: False

3. There is enough valid space to plant all the required flowers.
    flowerbed = [1, 0, 0, 0, 1]
    n = 1
    Output: True

4. No flowers need to be planted (n = 0).
    flowerbed = [1, 0, 1]
    n = 0
    Output: True