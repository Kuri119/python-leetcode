class Solution(object):
    def minimumAbsDifference(self, arr):
        """
        :type arr: List[int]
        :rtype: List[List[int]]
        """
        sorted_list = sorted(arr)
        min_abs = abs(sorted_list[0] - sorted_list[1])
        result = []
        for x in range(len(sorted_list)-1):
                min_abs_tmp = abs(sorted_list[x]-sorted_list[x+1])
                if (min_abs_tmp == min_abs):
                    result.append([sorted_list[x],sorted_list[x+1]])
                elif (min_abs_tmp < min_abs):
                    min_abs = min_abs_tmp
                    result = []
                    result.append([sorted_list[x],sorted_list[x+1]])
        return result
