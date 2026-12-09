# 📝 Squares of a Sorted Array (LeetCode)

🔗 [Problem Link](https://leetcode.com/problems/squares-of-a-sorted-array/?envType=problem-list-v2&envId=array)

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen) ![Language](https://img.shields.io/badge/Language-Python-blue)

### 💡 Tags
Array, Two Pointers, Sorting

### 🚀 Performance
- **Runtime:** N/A
- **Memory:** N/A

---

### 📜 Problem Description

Given an integer array  `nums`  sorted in  **non-decreasing**  order, return  *an array of  **the squares of each number**  sorted in non-decreasing order* .

OriginalPython3 **Example 1:**

```
Input: nums = [-4,-1,0,3,10]
Output: [0,1,9,16,100]
Explanation: After squaring, the array becomes [16,1,0,9,100].
After sorting, it becomes [0,1,9,16,100].

```

**Example 2:**

```
Input: nums = [-7,-3,2,3,11]
Output: [4,9,9,49,121]

```

**Constraints:**

	
- `1 <= nums.length <= 104`
	
- `-104 <= nums[i] <= 104`
	
- `nums`  is sorted in  **non-decreasing**  order.

 **Follow up:**  Squaring each element and sorting the new array is very trivial, could you find an  `O(n)`  solution using a different approach?