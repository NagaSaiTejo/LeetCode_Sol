class Solution:
    def fractionToDecimal(self,numerator:int,denominator:int)->str:
        if numerator==0:
            return "0"
        result=[]
        if (numerator<0)^(denominator<0):
            result.append("-")
        dividend=abs(numerator)
        divisor=abs(denominator)
        result.append(str(dividend//divisor))
        remainder=dividend%divisor
        if remainder==0:
            return "".join(result)
        result.append(".")
        remainderMap={}
        while remainder!=0:
            if remainder in remainderMap:
                result.insert(remainderMap[remainder],"(")
                result.append(")")
                break
            remainderMap[remainder]=len(result)
            remainder*=10
            result.append(str(remainder//divisor))
            remainder%=divisor
        return "".join(result)