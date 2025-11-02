def gcd(a: int, b: int) -> int:
    """
    计算两个整数的最大公约数（使用欧几里得算法）
    
    参数:
        a: 第一个整数
        b: 第二个整数
        
    返回:
        int: a和b的最大公约数
    """
    if b == 0:
        return a
    else:
        return gcd(b, a % b)


# 已知素数p和q
p = 1009
q = 3643
# 计算欧拉函数phi(n)，其中n = p*q
phi = (p - 1) * (q - 1)

# 初始化符合条件的e的总和
e_sum = 0
# 从3开始，以步长2枚举可能的e（仅考虑奇数）
e = 3

while e < phi:
    # 检查条件：e与phi互质，且e-1与p-1、q-1的最大公约数均为2
    if (gcd(e, phi) == 1 and 
        gcd(e - 1, p - 1) == 2 and 
        gcd(e - 1, q - 1) == 2):
        e_sum += e
    e += 2

print("The sum of e is", e_sum)