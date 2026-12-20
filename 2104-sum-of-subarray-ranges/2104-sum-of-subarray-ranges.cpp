class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        long long res=0;
        for(int i=0;i<nums.size();++i)
        {
            priority_queue<int>pq2,pq1;
            for(int j=i;j<nums.size();++j)
            {
                pq1.push(nums[j]);
                pq2.push(-1*nums[j]);
                res+=(pq1.top()-(-1*pq2.top()));
            }
        }
        return res;
    }
};
