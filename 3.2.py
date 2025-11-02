import random
from math import gcd
from sympy import mod_inverse


def is_prime(n: int) -> bool:
    """
    判断一个整数是否为素数
    
    参数:
        n: 待判断的整数
        
    返回:
        bool: 若n是素数则返回True，否则返回False
    """
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # 检查3到sqrt(n)之间的奇数是否能整除n
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def generate_large_prime(bits: int = 16) -> int:
    """
    生成指定比特长度的大素数
    
    参数:
        bits: 素数的比特长度，默认为16
        
    返回:
        int: 生成的大素数
    """
    while True:
        # 生成指定比特长度的随机整数
        num = random.getrandbits(bits)
        if is_prime(num):
            return num


def generate_rsa_keys(bits: int = 16) -> tuple[tuple[int, int], tuple[int, int]]:
    """
    生成RSA密钥对（公钥和私钥）
    
    参数:
        bits: 生成素数的比特长度，默认为16
        
    返回:
        tuple: 包含公钥和私钥的元组，格式为((e, n), (d, n))
            其中公钥为(e, n)，私钥为(d, n)
    """
    while True:
        p = generate_large_prime(bits)
        q = generate_large_prime(bits)
        # 确保p和q是不同的素数
        while p == q:
            q = generate_large_prime(bits)
        n = p * q
        phi_n = (p - 1) * (q - 1)
        e = 3  # 选择固定的公钥指数e=3
        # 确保e与phi_n互质
        if gcd(e, phi_n) == 1:
            break
    # 计算e在模phi_n下的逆元d
    d = mod_inverse(e, phi_n)
    return (e, n), (d, n)


def encrypt(plaintext: str, pub_key: tuple[int, int]) -> list[int]:
    """
    使用RSA公钥加密明文
    
    参数:
        plaintext: 待加密的明文字符串
        pub_key: RSA公钥，格式为(e, n)
        
    返回:
        list[int]: 加密后的密文列表
    """
    e, n = pub_key
    # 对明文中的每个字符进行加密：c = m^e mod n（m为字符的ASCII值）
    ciphertext = [pow(ord(char), e, n) for char in plaintext]
    return ciphertext


def decrypt(ciphertext: list[int], priv_key: tuple[int, int]) -> str:
    """
    使用RSA私钥解密密文
    
    参数:
        ciphertext: 待解密的密文列表
        priv_key: RSA私钥，格式为(d, n)
        
    返回:
        str: 解密后的明文字符串
    """
    d, n = priv_key
    # 对密文中的每个数值进行解密：m = c^d mod n（转换为对应字符）
    plaintext = ''.join(chr(pow(char, d, n)) for char in ciphertext)
    return plaintext


def rsa_test() -> None:
    """测试RSA加密解密流程"""
    # 生成密钥对
    pub_key, priv_key = generate_rsa_keys(bits=16)
    print("Public key:", pub_key)
    print("Private key:", priv_key)
    
    # 测试消息
    message = "Hello, RSA!"
    # 加密
    encrypted_message = encrypt(message, pub_key)
    print("Ciphertext:", encrypted_message)
    # 解密
    decrypted_message = decrypt(encrypted_message, priv_key)
    print("Plaintext:", decrypted_message)


# 执行测试
if __name__ == "__main__":
    rsa_test()