# 力扣与面试算法

[返回档案](README.md) · [复习计划](REVIEW.md)

**下一题为 [3. 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/)**。先手推 abba，再独立编码。验证空串、全重复、dvdf 和 abba。说明窗口为何可能连续收缩，以及两个指针累计移动次数为何是线性的。若已有提交，先看代码和思路再决定是否复做。

| 题号与链接 | 方法 | 已有证据 | 待复习 |
|---|---|---|---|
| [1 两数之和](https://leetcode.cn/problems/two-sum/) | 哈希查找 | 提交记录截图通过，未审阅代码 | 解释两个相同数字如何处理 |
| [217 存在重复元素](https://leetcode.cn/problems/contains-duplicate/) | 集合 | 提交记录截图通过，未审阅代码 | 首次发现重复就返回 |
| [242 有效的字母异位词](https://leetcode.cn/problems/valid-anagram/) | 计数 | 提交记录截图通过，未审阅代码 | 字符相同但次数不同 |
| [49 字母异位词分组](https://leetcode.cn/problems/group-anagrams/) | 排序后取元组作键 | 有提示，3 个示例通过，能解释 append 缩进。正式提交待核验 | 从空白重写，解释键为何可哈希 |
| [3 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) | 滑动窗口 | 已讲概念，代码待验收 | 手推 abba |

## 选题与复习

每周 2 小时，参考[热题 100](https://leetcode.cn/studyplan/top-100-liked/)和[面试经典 150](https://leetcode.cn/studyplan/top-interview-150/)。按当前缺口选一道主练题，随后优先考虑 438（窗口与频次）、128（哈希）、283（双指针）和 347（高频元素）。候选顺序可以变化。

每题区分示例运行、正式提交、独立复写和能解释复杂度。下一次学习先回看最小反例，一周后再独立复写一次。记录格式为题号、解法、时间与空间复杂度、提示程度、提交证据和下次复习点。
