class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    longestConsecutive(nums) {
        const numsHash = new Set(nums);
        let longest = 0;

        for(let num of nums) {
            if(!numsHash.has(num - 1)) {
                let length = 1;
                while(numsHash.has(num + length)) {
                    length++;
                }
                longest = Math.max(longest, length)
            }
            
        }

        return longest;
    }
}
