__b0__ = __builtins__.__dict__ if hasattr(__builtins__, '__dict__') else __builtins__
__b0__['__import__']('sys').setrecursionlimit(__b0__['max'](__b0__['__import__']('sys').getrecursionlimit(), 4000))

def _sd(d, k):
    X1 = __b0__
    return X1['bytes']([X2 ^ X3 for X2, X3 in X1['zip'](d, k)])
from random import randint, shuffle

def _xn117921429(_cs73):
    _b = __b0__
    list = _b['list']
    bytes = _b['bytes']
    bytearray = _b['bytearray']
    range = _b['range']
    len = _b['len']
    getattr = _b['getattr']
    setattr = _b['setattr']
    isinstance = _b['isinstance']
    object = _b['object']
    dict = _b['dict']
    vars = _b['vars']
    globals = _b['globals']
    int = _b['int']
    hasattr = _b['hasattr']
    type = _b['type']
    zip = _b['zip']
    tuple = _b['tuple']
    slice = _b['slice']
    iter = _b['iter']
    reversed = _b['reversed']
    next = _b['next']
    float = _b['float']
    enumerate = _b['enumerate']
    exec = _b['exec']
    repr = _b['repr']
    min = _b['min']
    MemoryError = _b['MemoryError']
    RecursionError = _b['RecursionError']
    RuntimeError = _b['RuntimeError']
    OSError = _b['OSError']
    ValueError = _b['ValueError']
    NameError = _b['NameError']
    UnboundLocalError = _b['UnboundLocalError']
    KeyError = _b['KeyError']
    Exception = _b['Exception']
    _r49 = (((_cs73[1] * 5 & 18446744073709551615) << 7 | (_cs73[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp44 = _cs73[1] << 17 & 18446744073709551615
    _cs73[2] ^= _cs73[0]
    _cs73[3] ^= _cs73[1]
    _cs73[1] ^= _cs73[2]
    _cs73[0] ^= _cs73[3]
    _cs73[2] ^= _tmp44
    _cs73[3] = (_cs73[3] << 45 | _cs73[3] >> 19) & 18446744073709551615
    return _r49

def _xd117921429(_v089, _v133, _k54):
    _b = __b0__
    list = _b['list']
    bytes = _b['bytes']
    bytearray = _b['bytearray']
    range = _b['range']
    len = _b['len']
    getattr = _b['getattr']
    setattr = _b['setattr']
    isinstance = _b['isinstance']
    object = _b['object']
    dict = _b['dict']
    vars = _b['vars']
    globals = _b['globals']
    int = _b['int']
    hasattr = _b['hasattr']
    type = _b['type']
    zip = _b['zip']
    tuple = _b['tuple']
    slice = _b['slice']
    iter = _b['iter']
    reversed = _b['reversed']
    next = _b['next']
    float = _b['float']
    enumerate = _b['enumerate']
    exec = _b['exec']
    repr = _b['repr']
    min = _b['min']
    MemoryError = _b['MemoryError']
    RecursionError = _b['RecursionError']
    RuntimeError = _b['RuntimeError']
    OSError = _b['OSError']
    ValueError = _b['ValueError']
    NameError = _b['NameError']
    UnboundLocalError = _b['UnboundLocalError']
    KeyError = _b['KeyError']
    Exception = _b['Exception']
    _delta47 = 2654435769
    _s18 = _delta47 * 32 & 4294967295
    for _ in range(32):
        _v133 = _v133 - ((_v089 << 4 ^ _v089 >> 5) + _v089 ^ _s18 + _k54[_s18 >> 11 & 3]) & 4294967295
        _s18 = _s18 - _delta47 & 4294967295
        _v089 = _v089 - ((_v133 << 4 ^ _v133 >> 5) + _v133 ^ _s18 + _k54[_s18 & 3]) & 4294967295
    return (_v089, _v133)
_ub117921429 = __b0__['object']()

def _cser117921429(_c):
    _b = __b0__
    list = _b['list']
    bytes = _b['bytes']
    bytearray = _b['bytearray']
    range = _b['range']
    len = _b['len']
    getattr = _b['getattr']
    setattr = _b['setattr']
    isinstance = _b['isinstance']
    object = _b['object']
    dict = _b['dict']
    vars = _b['vars']
    globals = _b['globals']
    int = _b['int']
    hasattr = _b['hasattr']
    type = _b['type']
    zip = _b['zip']
    tuple = _b['tuple']
    slice = _b['slice']
    iter = _b['iter']
    reversed = _b['reversed']
    next = _b['next']
    float = _b['float']
    enumerate = _b['enumerate']
    exec = _b['exec']
    repr = _b['repr']
    min = _b['min']
    MemoryError = _b['MemoryError']
    RecursionError = _b['RecursionError']
    RuntimeError = _b['RuntimeError']
    OSError = _b['OSError']
    ValueError = _b['ValueError']
    NameError = _b['NameError']
    UnboundLocalError = _b['UnboundLocalError']
    KeyError = _b['KeyError']
    Exception = _b['Exception']
    _parts = []

    def _add(_x):
        _parts.append(len(_x).to_bytes(4, 'little'))
        _parts.append(_x)
    _add(_c.co_code)
    _add(repr((_c.co_argcount, _c.co_posonlyargcount, _c.co_kwonlyargcount, _c.co_nlocals, _c.co_stacksize)).encode())
    _add(repr(_c.co_names).encode())
    _add(repr(_c.co_varnames).encode())
    _add(repr(_c.co_freevars).encode())
    _add(repr(_c.co_cellvars).encode())
    _add(getattr(_c, 'co_exceptiontable', b''))
    for _k in _c.co_consts:
        if hasattr(_k, 'co_code'):
            _add(_cser117921429(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init117921429():
    _b = __b0__
    list = _b['list']
    bytes = _b['bytes']
    bytearray = _b['bytearray']
    range = _b['range']
    len = _b['len']
    getattr = _b['getattr']
    setattr = _b['setattr']
    isinstance = _b['isinstance']
    object = _b['object']
    dict = _b['dict']
    vars = _b['vars']
    globals = _b['globals']
    int = _b['int']
    hasattr = _b['hasattr']
    type = _b['type']
    zip = _b['zip']
    tuple = _b['tuple']
    slice = _b['slice']
    iter = _b['iter']
    reversed = _b['reversed']
    next = _b['next']
    float = _b['float']
    enumerate = _b['enumerate']
    exec = _b['exec']
    repr = _b['repr']
    min = _b['min']
    MemoryError = _b['MemoryError']
    RecursionError = _b['RecursionError']
    RuntimeError = _b['RuntimeError']
    OSError = _b['OSError']
    ValueError = _b['ValueError']
    NameError = _b['NameError']
    UnboundLocalError = _b['UnboundLocalError']
    KeyError = _b['KeyError']
    Exception = _b['Exception']
    _gsys = __b0__['__import__']('sys')
    if getattr(_gsys, 'gettrace')() or getattr(_gsys, 'getprofile')():
        raise OSError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise OSError()
    _c1 = bytearray()
    _ek1 = (424725851, 508781748, 325933643, 1621222969)
    _ed1 = [218, 22, 147, 99, 206, 145, 31, 243]
    for _bi42 in range(0, len(_ed1), 8):
        _v089 = _ed1[_bi42] << 24 | _ed1[_bi42 + 1] << 16 | _ed1[_bi42 + 2] << 8 | _ed1[_bi42 + 3]
        _v133 = _ed1[_bi42 + 4] << 24 | _ed1[_bi42 + 5] << 16 | _ed1[_bi42 + 6] << 8 | _ed1[_bi42 + 7]
        _v089, _v133 = _xd117921429(_v089, _v133, _ek1)
        _c1.extend([_v089 >> 24 & 255, _v089 >> 16 & 255, _v089 >> 8 & 255, _v089 & 255, _v133 >> 24 & 255, _v133 >> 16 & 255, _v133 >> 8 & 255, _v133 & 255])
    _c1 = _c1[:1]
    _cz1 = bytearray(_c1)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz1)) or (_mp[1] >= len(_cz1)):
            raise OSError()
        _cz1[_mp[0]] = 0
        _cz1[_mp[1]] = 0
    _iv1 = __b0__['__import__']('hmac').new(b'=\xaa\xd8a\x9b\x91\xff\xc9\x11\xf5|\xce\xd4X\xbb\xbf,\xe07S\xc9\xbd\xfa\x0f\xf0\x16\x9d\xc9WVt\x06', bytes([1]) + bytes(_cz1), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv1, b'l\x1f\x0cW\xb2E\xa4\\6\x88\xac\xc5\xe2\xc9\xd16{\xbc\xad\x1b\xf6\xa4\xfeU\xc0F2Jf\xbd\x1e\x02'):
        raise OSError()
    _mb1 = _iv1[0] % 255 + 1
    _cs1 = [w ^ int.from_bytes(_iv1[:8], 'little') for w in [2937062056489021493, 7594114243988903372, 14637879763096916379, 15777058906342392302]]
    for _bi42 in range(len(_c1)):
        _c1[_bi42] ^= _xn117921429(_cs1) & 255
    _c3 = bytearray()
    _ek3 = (1936364666, 131856676, 3450514499, 1830941901)
    _ed3 = [9, 203, 74, 18, 82, 228, 218, 112]
    for _bi42 in range(0, len(_ed3), 8):
        _v089 = _ed3[_bi42] << 24 | _ed3[_bi42 + 1] << 16 | _ed3[_bi42 + 2] << 8 | _ed3[_bi42 + 3]
        _v133 = _ed3[_bi42 + 4] << 24 | _ed3[_bi42 + 5] << 16 | _ed3[_bi42 + 6] << 8 | _ed3[_bi42 + 7]
        _v089, _v133 = _xd117921429(_v089, _v133, _ek3)
        _c3.extend([_v089 >> 24 & 255, _v089 >> 16 & 255, _v089 >> 8 & 255, _v089 & 255, _v133 >> 24 & 255, _v133 >> 16 & 255, _v133 >> 8 & 255, _v133 & 255])
    _c0 = bytearray()
    _ek0 = (3182784585, 455267856, 3734300483, 1860936457)
    _ed0 = [54, 48, 57, 55, 116, 78, 179, 109, 74, 128, 100, 216, 31, 171, 150, 135, 153, 78, 212, 221, 172, 187, 125, 104, 120, 117, 211, 233, 162, 62, 74, 157, 136, 199, 192, 184, 227, 158, 14, 227, 252, 141, 84, 220, 18, 252, 247, 207, 194, 201, 104, 99, 83, 21, 86, 115, 112, 174, 220, 130, 96, 253, 230, 178, 143, 7, 67, 197, 90, 117, 79, 114, 255, 153, 215, 92, 20, 208, 159, 165, 254, 182, 99, 22, 5, 115, 5, 123, 219, 139, 252, 189, 191, 183, 48, 159, 92, 199, 152, 69, 152, 174, 182, 5, 189, 55, 91, 123, 10, 98, 119, 162, 34, 34, 20, 8, 123, 135, 224, 245, 106, 150, 72, 85, 181, 208, 163, 153, 136, 254, 180, 39, 14, 212, 181, 185]
    for _bi42 in range(0, len(_ed0), 8):
        _v089 = _ed0[_bi42] << 24 | _ed0[_bi42 + 1] << 16 | _ed0[_bi42 + 2] << 8 | _ed0[_bi42 + 3]
        _v133 = _ed0[_bi42 + 4] << 24 | _ed0[_bi42 + 5] << 16 | _ed0[_bi42 + 6] << 8 | _ed0[_bi42 + 7]
        _v089, _v133 = _xd117921429(_v089, _v133, _ek0)
        _c0.extend([_v089 >> 24 & 255, _v089 >> 16 & 255, _v089 >> 8 & 255, _v089 & 255, _v133 >> 24 & 255, _v133 >> 16 & 255, _v133 >> 8 & 255, _v133 & 255])
    _c0 = _c0[:129]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 89), (7, 102), (11, 114)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise OSError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'=\xaa\xd8a\x9b\x91\xff\xc9\x11\xf5|\xce\xd4X\xbb\xbf,\xe07S\xc9\xbd\xfa\x0f\xf0\x16\x9d\xc9WVt\x06', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b"c\xbcw8\xd9\x9cA\x92x\xc1\xcd$\x9cu\\\xfdcU\x00'\x02`\xbf\xbeUxJ\\\xb2\x06\xfa)"):
        raise OSError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [10835627606874497583, 7952723275050910154, 2361806674609032256, 15397676649989205315]]
    for _bi42 in range(len(_c0)):
        _c0[_bi42] ^= _xn117921429(_cs0) & 255
    _c2 = bytearray()
    _ek2 = (341111857, 3761070854, 225782038, 897427665)
    _ed2 = [207, 46, 203, 140, 30, 193, 103, 229]
    for _bi42 in range(0, len(_ed2), 8):
        _v089 = _ed2[_bi42] << 24 | _ed2[_bi42 + 1] << 16 | _ed2[_bi42 + 2] << 8 | _ed2[_bi42 + 3]
        _v133 = _ed2[_bi42 + 4] << 24 | _ed2[_bi42 + 5] << 16 | _ed2[_bi42 + 6] << 8 | _ed2[_bi42 + 7]
        _v089, _v133 = _xd117921429(_v089, _v133, _ek2)
        _c2.extend([_v089 >> 24 & 255, _v089 >> 16 & 255, _v089 >> 8 & 255, _v089 & 255, _v133 >> 24 & 255, _v133 >> 16 & 255, _v133 >> 8 & 255, _v133 & 255])
    _c2 = _c2[:1]
    _cz2 = bytearray(_c2)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz2)) or (_mp[1] >= len(_cz2)):
            raise OSError()
        _cz2[_mp[0]] = 0
        _cz2[_mp[1]] = 0
    _iv2 = __b0__['__import__']('hmac').new(b'=\xaa\xd8a\x9b\x91\xff\xc9\x11\xf5|\xce\xd4X\xbb\xbf,\xe07S\xc9\xbd\xfa\x0f\xf0\x16\x9d\xc9WVt\x06', bytes([2]) + bytes(_cz2), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv2, b'J\xb9$*K\xee\xaa\x07\xe7\xf8\x87\xfe\x1e\xd4|\xd2\x9e\x8e\xb3?9Q\xdf<\xb8c\xc1\xb8l\\\xf3\x9c'):
        raise OSError()
    _mb2 = _iv2[0] % 255 + 1
    _cs2 = [w ^ int.from_bytes(_iv2[:8], 'little') for w in [17131728045229448650, 3804230864378913474, 15486400767416507197, 1434171167259367110]]
    for _bi42 in range(len(_c2)):
        _c2[_bi42] ^= _xn117921429(_cs2) & 255
    _ot0 = [96, 89, 204, 136, 31, 106, 203, 94, 223, 27, 162, 246, 150, 115, 118, 245, 155, 76, 117, 200, 180, 21, 154, 214, 56, 151, 183, 188, 25, 75, 107, 80, 185, 39, 152, 30, 224, 126, 166, 146, 16, 24, 63, 60, 253, 95, 219, 84, 105, 102, 36, 178, 77, 211, 215, 72, 160, 236, 194, 2, 9, 140, 220, 125, 10, 239, 44, 149, 101, 113, 228, 14, 159, 153, 41, 57, 222, 38, 68, 42, 69, 52, 139, 193, 111, 122, 83, 181, 229, 134, 233, 90, 199, 120, 103, 110, 227, 123, 213, 177, 4, 5, 13, 241, 112, 148, 35, 142, 79, 251, 170, 19, 192, 66, 131, 172, 91, 175, 217, 87, 45, 59, 169, 81, 73, 71, 133, 58, 179, 184, 22, 20, 17, 85, 128, 12, 171, 205, 119, 231, 109, 230, 49, 186, 78, 124, 62, 197, 157, 207, 86, 221, 158, 209, 54, 18, 8, 51, 248, 189, 50, 174, 141, 190, 132, 226, 92, 32, 99, 240, 243, 212, 82, 206, 252, 249, 7, 1, 65, 196, 137, 208, 202, 43, 167, 210, 225, 232, 143, 156, 29, 173, 250, 108, 53, 26, 130, 88, 61, 114, 168, 216, 176, 67, 242, 164, 129, 191, 46, 201, 247, 244, 70, 198, 163, 234, 218, 34, 147, 138, 254, 145, 97, 74, 33, 64, 6, 237, 15, 3, 127, 23, 165, 116, 255, 238, 47, 93, 135, 28, 235, 182, 11, 195, 37, 40, 100, 0, 187, 98, 121, 48, 144, 161, 104, 55]
    _hm0 = [(2, '_hf0_0'), (254, '_hf0_1'), (7, '_hf0_2'), (1, '_hf0_3'), (133, '_hf0_4'), (8, '_hf0_5')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'P\xeb\xf1M\xbf)k\x91A"\x03\x90\xe1\xda\n\x98'[j % 16] for j, b in enumerate([52, 142, 151, 109, 224, 65, 13, 161, 30, 18, 43, 227, 205, 182, 38, 251, 124, 133, 221, 42, 147, 77, 71, 225, 109, 80, 47, 248, 205, 184, 38, 237, 121, 209, 251, 109, 203, 20, 15, 202, 49, 9, 50, 205, 218, 172, 55, 244, 11, 159, 172, 71, 159, 64, 13, 177, 55, 2, 106, 227, 193, 175, 48, 234, 49, 130, 130, 40, 159, 124, 5, 243, 46, 87, 109, 244, 173, 181, 105, 249, 60, 174, 131, 63, 208, 91, 67, 179, 34, 67, 109, 254, 142, 174, 42, 249, 51, 136, 148, 62, 204, 9, 7, 254, 34, 67, 111, 176, 151, 187, 120, 241, 49, 137, 157, 40, 159, 14, 78, 226, 102, 0, 35, 181, 193, 174, 35, 146, 112, 152, 223, 44, 207, 89, 14, 255, 37, 10, 117, 185, 218, 168, 111, 236, 37, 153, 159, 109, 207, 2, 89, 155, 37, 71, 101, 176, 190, 178, 108, 168, 15, 218, 217, 62, 147, 69, 71, 242, 109, 76, 47, 247, 205, 190, 38, 232, 124, 153, 221, 37, 147, 75, 71, 228, 104, 24, 9, 176, 147, 191, 126, 237, 34, 133, 209, 61, 148, 24, 97, 245, 36, 68, 35, 207, 137, 188, 58, 199, 98, 195, 130, 97, 211, 5, 8, 189, 47, 14, 100, 188, 133, 246, 122, 180, 34, 199, 153, 97, 221, 5, 30, 184, 123, 40, 35, 227, 207, 170, 101, 232, 120, 194, 202, 63, 218, 93, 30, 227, 47, 2, 115, 187, 208, 208, 110, 253, 54, 203, 174, 37, 217, 25, 52, 162, 105, 81, 47, 252, 205, 185, 38, 246, 124, 140, 221, 41, 147, 89, 71, 227, 109, 74, 47, 242, 205, 175, 35, 162, 90, 203, 130, 99, 222, 89, 27, 244, 47, 70, 43, 243, 186, 190, 81, 232, 123, 218, 172, 16, 150, 18, 25, 244, 53, 87, 113, 254, 193, 170, 33, 170, 90, 143, 148, 43, 159, 118, 3, 247, 113, 125, 55, 184, 146, 246, 102, 180, 51, 199, 159, 97, 216, 5, 15, 189, 49, 14, 113, 188, 137, 246, 104, 180, 37, 194, 203, 71, 159, 91, 48, 245, 26, 82, 40, 161, 188, 135, 55, 234, 11, 143, 170, 61, 148, 24, 54, 204, 106, 80, 88, 244, 186, 170, 33, 170, 13, 182, 202, 63, 218, 93, 30, 227, 47, 2, 115, 187, 210, 208, 110, 253, 54, 203, 174, 37, 217, 25, 52, 164, 105, 81, 47, 252, 205, 185, 38, 246, 124, 140, 221, 41, 147, 89, 71, 227, 109, 74, 47, 242, 205, 175, 35, 162, 90, 203, 130, 22, 146, 24, 54, 189, 50, 121, 46, 162, 188, 231, 121, 195, 125, 217, 172, 97, 204, 114, 70, 160, 28, 25, 113, 245, 149, 175, 120, 246, 112, 155, 218, 124, 181])))
    _ot1 = [146, 173, 83, 109, 179, 30, 79, 91, 39, 14, 28, 210, 113, 92, 232, 136, 190, 95, 186, 245, 44, 0, 177, 137, 133, 89, 98, 82, 3, 72, 135, 141, 219, 118, 242, 215, 211, 183, 213, 157, 241, 13, 195, 175, 52, 247, 201, 68, 112, 236, 58, 199, 126, 1, 187, 131, 127, 25, 15, 11, 140, 152, 138, 57, 54, 117, 130, 33, 116, 48, 19, 31, 160, 129, 67, 111, 238, 21, 103, 221, 34, 104, 80, 16, 93, 43, 62, 110, 81, 150, 46, 17, 12, 5, 56, 115, 166, 148, 94, 99, 225, 107, 41, 184, 66, 248, 18, 254, 176, 61, 167, 222, 6, 125, 90, 229, 154, 204, 36, 70, 174, 255, 32, 197, 84, 42, 35, 77, 143, 250, 2, 37, 214, 76, 237, 145, 106, 226, 182, 153, 24, 223, 96, 73, 217, 212, 209, 171, 87, 69, 63, 228, 144, 139, 158, 123, 188, 240, 162, 59, 224, 132, 246, 49, 121, 55, 227, 253, 252, 64, 134, 235, 97, 53, 230, 147, 102, 23, 185, 9, 191, 101, 65, 51, 220, 244, 60, 202, 128, 156, 168, 189, 50, 164, 239, 170, 208, 38, 181, 40, 85, 249, 198, 75, 108, 151, 88, 20, 22, 192, 86, 200, 47, 27, 120, 74, 231, 159, 165, 163, 122, 124, 216, 105, 26, 207, 29, 149, 180, 172, 114, 4, 205, 119, 7, 196, 142, 218, 233, 251, 206, 78, 8, 100, 203, 10, 71, 161, 155, 178, 194, 234, 169, 45, 243, 193]
    _hm1 = []
    _hs1 = b''
    _ot2 = [165, 144, 28, 139, 224, 57, 82, 91, 107, 23, 86, 201, 131, 136, 40, 234, 230, 64, 16, 68, 216, 2, 226, 52, 27, 71, 30, 249, 50, 203, 108, 14, 77, 10, 81, 31, 179, 48, 67, 29, 146, 255, 194, 49, 115, 25, 245, 56, 15, 17, 222, 159, 237, 195, 214, 193, 190, 1, 158, 253, 207, 254, 38, 65, 187, 89, 189, 143, 153, 33, 94, 175, 62, 128, 138, 117, 142, 111, 227, 177, 109, 156, 145, 121, 127, 66, 133, 8, 246, 76, 104, 122, 63, 206, 212, 250, 247, 13, 87, 80, 129, 84, 248, 18, 75, 200, 252, 37, 241, 152, 43, 167, 70, 120, 135, 174, 161, 240, 213, 239, 163, 125, 79, 154, 112, 54, 74, 39, 124, 236, 9, 95, 96, 59, 51, 157, 113, 58, 188, 85, 19, 182, 196, 116, 225, 126, 78, 132, 223, 101, 232, 119, 114, 118, 72, 171, 99, 147, 197, 219, 149, 26, 93, 24, 173, 7, 166, 53, 103, 41, 151, 42, 199, 47, 184, 233, 55, 172, 5, 210, 205, 192, 46, 204, 209, 170, 141, 217, 202, 102, 45, 211, 169, 73, 228, 44, 221, 218, 238, 183, 181, 160, 178, 106, 35, 251, 155, 242, 34, 140, 105, 186, 180, 92, 134, 60, 88, 11, 123, 4, 150, 164, 231, 215, 176, 198, 185, 3, 220, 191, 83, 162, 208, 100, 244, 168, 243, 97, 110, 98, 22, 0, 137, 6, 61, 32, 20, 130, 229, 235, 90, 69, 36, 148, 21, 12]
    _hm2 = []
    _hs2 = b''
    _consts47 = [0, 2, 1, 10, 4594, 3430174, 3430175, 7741, 7738]
    _names68 = ['randint', 'shuffle']
    _h = __b0__['__import__']('hmac').new(b'fv\xcf\xb0\xb4\xeb\x89\x02\xc4Bi\xda\x1c\xf6\xbaf\xd3\xf8\xb6\xd4\xb1\x00\xa9\xea\x0euZ\\.\x82\x10$', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
    _h.update(len(_iv0).to_bytes(4, 'little'))
    _h.update(_iv0)
    _h.update(len(_c0).to_bytes(4, 'little'))
    _h.update(bytes(_c0))
    _h.update(len(_ot0).to_bytes(4, 'little'))
    _h.update(bytes(_ot0))
    _h.update(len(_hs0).to_bytes(4, 'little'))
    _h.update(_hs0)
    _hmr0 = __b0__['repr'](_hm0).encode()
    _h.update(len(_hmr0).to_bytes(4, 'little'))
    _h.update(_hmr0)
    _h.update(bytes([_mb0]))
    _h.update(len(_iv1).to_bytes(4, 'little'))
    _h.update(_iv1)
    _h.update(len(_c1).to_bytes(4, 'little'))
    _h.update(bytes(_c1))
    _h.update(len(_ot1).to_bytes(4, 'little'))
    _h.update(bytes(_ot1))
    _h.update(len(_hs1).to_bytes(4, 'little'))
    _h.update(_hs1)
    _hmr1 = __b0__['repr'](_hm1).encode()
    _h.update(len(_hmr1).to_bytes(4, 'little'))
    _h.update(_hmr1)
    _h.update(bytes([_mb1]))
    _h.update(len(_iv2).to_bytes(4, 'little'))
    _h.update(_iv2)
    _h.update(len(_c2).to_bytes(4, 'little'))
    _h.update(bytes(_c2))
    _h.update(len(_ot2).to_bytes(4, 'little'))
    _h.update(bytes(_ot2))
    _h.update(len(_hs2).to_bytes(4, 'little'))
    _h.update(_hs2)
    _hmr2 = __b0__['repr'](_hm2).encode()
    _h.update(len(_hmr2).to_bytes(4, 'little'))
    _h.update(_hmr2)
    _h.update(bytes([_mb2]))
    _tr = __b0__['repr'](_consts47).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names68).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser117921429(_vm117921429.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b"\xad\x94\xff\xb1'I\x8c\x12\x1a>\x85\xe0\xd83\xf5\x9a\xd7\x1e\xbce \xd2}\xe2\xcc&b\xe5\x14&d\xc3"):
        raise OSError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {2: _ns0['_hf0_0'], 254: _ns0['_hf0_1'], 7: _ns0['_hf0_2'], 1: _ns0['_hf0_3'], 133: _ns0['_hf0_4'], 8: _ns0['_hf0_5']}
    _dh1 = {}
    _dh2 = {}
    return ([bytes(_c0), bytes(_c1), bytes(_c2)], [_ot0, _ot1, _ot2], [_dh0, _dh1, _dh2], _consts47, _names68, [_mb0, _mb1, _mb2])
_vcf117921429 = [None]

def _vm117921429(*_a11):
    _b = __b0__
    list = _b['list']
    bytes = _b['bytes']
    bytearray = _b['bytearray']
    range = _b['range']
    len = _b['len']
    getattr = _b['getattr']
    setattr = _b['setattr']
    isinstance = _b['isinstance']
    object = _b['object']
    dict = _b['dict']
    vars = _b['vars']
    globals = _b['globals']
    int = _b['int']
    hasattr = _b['hasattr']
    type = _b['type']
    zip = _b['zip']
    tuple = _b['tuple']
    slice = _b['slice']
    iter = _b['iter']
    reversed = _b['reversed']
    next = _b['next']
    float = _b['float']
    enumerate = _b['enumerate']
    exec = _b['exec']
    repr = _b['repr']
    min = _b['min']
    MemoryError = _b['MemoryError']
    RecursionError = _b['RecursionError']
    RuntimeError = _b['RuntimeError']
    OSError = _b['OSError']
    ValueError = _b['ValueError']
    NameError = _b['NameError']
    UnboundLocalError = _b['UnboundLocalError']
    KeyError = _b['KeyError']
    Exception = _b['Exception']
    _gsys = __b0__['__import__']('sys')
    if getattr(_gsys, 'gettrace')() or getattr(_gsys, 'getprofile')():
        raise OSError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise OSError()
    _sent23 = object()
    _unb75 = _ub117921429
    if _vcf117921429[0] is None:
        _vcf117921429[0] = _init117921429()
    _cb, _ots, _dhs, _consts47, _names68, _mbs = _vcf117921429[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _c1 = bytearray(_cb[1])
    _ot1 = _ots[1]
    _dh1 = _dhs[1]
    _mb1 = _mbs[1]
    _c2 = bytearray(_cb[2])
    _ot2 = _ots[2]
    _dh2 = _dhs[2]
    _mb2 = _mbs[2]
    _shared59 = [[] for _ in range(2)]
    _loc92 = list(_a11[:2]) + [_unb75] * 3
    _gl99 = __b0__['globals']()
    _bi42 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _stk1 = []
    _pc1 = 0
    _regs1 = [None] * 8
    _eh1 = []
    _stk2 = []
    _pc2 = 0
    _regs2 = [None] * 8
    _eh2 = []
    _segs = [(0, 4)]
    _si37 = 0
    for _seg_vm24, _seg_n13 in _segs:
        if _seg_vm24 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op31 = _ot0[_c0[_pc0] & 255]
                    if _op31 in _dh0:
                        _pc0 = _dh0[_op31](_stk0, _loc92, _consts47, _names68, _gl99, _c0, _pc0, _regs0, _shared59, _bi42, _unb75)
                        continue
                    if _op31 < 80:
                        if _op31 < 32:
                            if _op31 < 19:
                                if _op31 < 6:
                                    if _op31 < 4:
                                        if _op31 == 3:
                                            _loc92[_c0[_pc0 + 1]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op31 < 5:
                                        if _op31 == 4:
                                            _tmp44 = _names68[_c0[_pc0 + 1]]
                                            if _tmp44 in _gl99:
                                                _stk0.append(_gl99[_tmp44])
                                            elif _tmp44 in _bi42:
                                                _stk0.append(_bi42[_tmp44])
                                            else:
                                                raise NameError("name '%s' is not defined" % _tmp44)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op31 == 5:
                                        _gl99[_names68[_c0[_pc0 + 1]]] = _stk0.pop()
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op31 < 17:
                                    if _op31 < 16:
                                        if _op31 == 6:
                                            _stk0.append(_stk0[-1])
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op31 == 16:
                                        _b45 = _stk0.pop()
                                        _a11 = _stk0.pop()
                                        _stk0.append(_a11 + _b45)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 < 18:
                                    if _op31 == 17:
                                        _b45 = _stk0.pop()
                                        _a11 = _stk0.pop()
                                        _stk0.append(_a11 - _b45)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 == 18:
                                    _b45 = _stk0.pop()
                                    _a11 = _stk0.pop()
                                    _stk0.append(_a11 * _b45)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 < 23:
                                if _op31 < 21:
                                    if _op31 < 20:
                                        if _op31 == 19:
                                            _b45 = _stk0.pop()
                                            _a11 = _stk0.pop()
                                            _stk0.append(_a11 % _b45)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op31 == 20:
                                        _b45 = _stk0.pop()
                                        _a11 = _stk0.pop()
                                        _stk0.append(_a11 // _b45)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 < 22:
                                    if _op31 == 21:
                                        _b45 = _stk0.pop()
                                        _a11 = _stk0.pop()
                                        _stk0.append(_a11 ** _b45)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 == 22:
                                    _b45 = _stk0.pop()
                                    _a11 = _stk0.pop()
                                    _stk0.append(_a11 ^ _b45)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 < 25:
                                if _op31 < 24:
                                    if _op31 == 23:
                                        _b45 = _stk0.pop()
                                        _a11 = _stk0.pop()
                                        _stk0.append(_a11 & _b45)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 == 24:
                                    _b45 = _stk0.pop()
                                    _a11 = _stk0.pop()
                                    _stk0.append(_a11 | _b45)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 < 26:
                                if _op31 == 25:
                                    _b45 = _stk0.pop()
                                    _a11 = _stk0.pop()
                                    _stk0.append(_a11 << _b45)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 == 26:
                                _b45 = _stk0.pop()
                                _a11 = _stk0.pop()
                                _stk0.append(_a11 >> _b45)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op31 < 52:
                            if _op31 < 48:
                                if _op31 < 33:
                                    if _op31 == 32:
                                        _stk0.append(-_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 < 34:
                                    if _op31 == 33:
                                        _stk0.append(~_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 == 34:
                                    _stk0.append(not _stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 < 50:
                                if _op31 < 49:
                                    if _op31 == 48:
                                        _b45 = _stk0.pop()
                                        _a11 = _stk0.pop()
                                        _stk0.append(_a11 == _b45)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 == 49:
                                    _b45 = _stk0.pop()
                                    _a11 = _stk0.pop()
                                    _stk0.append(_a11 != _b45)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 < 51:
                                if _op31 == 50:
                                    _b45 = _stk0.pop()
                                    _a11 = _stk0.pop()
                                    _stk0.append(_a11 < _b45)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 == 51:
                                _b45 = _stk0.pop()
                                _a11 = _stk0.pop()
                                _stk0.append(_a11 > _b45)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op31 < 56:
                            if _op31 < 54:
                                if _op31 < 53:
                                    if _op31 == 52:
                                        _b45 = _stk0.pop()
                                        _a11 = _stk0.pop()
                                        _stk0.append(_a11 <= _b45)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 == 53:
                                    _b45 = _stk0.pop()
                                    _a11 = _stk0.pop()
                                    _stk0.append(_a11 >= _b45)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 < 55:
                                if _op31 == 54:
                                    _b45 = _stk0.pop()
                                    _a11 = _stk0.pop()
                                    _stk0.append(_a11 is _b45)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 == 55:
                                _b45 = _stk0.pop()
                                _a11 = _stk0.pop()
                                _stk0.append(_a11 is not _b45)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op31 < 65:
                            if _op31 < 64:
                                if _op31 == 56:
                                    _b45 = _stk0.pop()
                                    _a11 = _stk0.pop()
                                    _stk0.append(_a11 in _b45)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 == 64:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                            else:
                                _pc0 += 1
                        elif _op31 < 66:
                            if _op31 == 65:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                            else:
                                _pc0 += 1
                        elif _op31 == 66:
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                        else:
                            _pc0 += 1
                    elif _op31 < 121:
                        if _op31 < 87:
                            if _op31 < 83:
                                if _op31 < 81:
                                    if _op31 == 80:
                                        _tmp44 = _c0[_pc0 + 1]
                                        if _tmp44:
                                            _val41 = _stk0[-_tmp44:]
                                            del _stk0[-_tmp44:]
                                        else:
                                            _val41 = []
                                        _stk0.append(_stk0.pop()(*_val41))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op31 < 82:
                                    if _op31 == 81:
                                        _stk0.append(getattr(_stk0.pop(), _names68[_c0[_pc0 + 1]]))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op31 == 82:
                                    _val41 = _stk0.pop()
                                    setattr(_stk0.pop(), _names68[_c0[_pc0 + 1]], _val41)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op31 < 85:
                                if _op31 < 84:
                                    if _op31 == 83:
                                        _tmp44 = _c0[_pc0 + 2]
                                        _val41 = [_stk0.pop() for _ in range(_tmp44)][::-1]
                                        _stk0.append(getattr(_stk0.pop(), _names68[_c0[_pc0 + 1]])(*_val41))
                                        _pc0 += 3
                                    else:
                                        _pc0 += 1
                                elif _op31 == 84:
                                    _tmp44 = _c0[_pc0 + 1]
                                    if _tmp44:
                                        _val41 = _stk0[-_tmp44:]
                                        del _stk0[-_tmp44:]
                                    else:
                                        _val41 = []
                                    _stk0.append(_val41)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op31 < 86:
                                if _op31 == 85:
                                    _tmp44 = _c0[_pc0 + 1]
                                    if _tmp44:
                                        _val41 = tuple(_stk0[-_tmp44:])
                                        del _stk0[-_tmp44:]
                                    else:
                                        _val41 = ()
                                    _stk0.append(_val41)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op31 == 86:
                                _b45 = _stk0.pop()
                                _a11 = _stk0.pop()
                                _stk0.append(_a11[_b45])
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op31 < 96:
                            if _op31 < 89:
                                if _op31 < 88:
                                    if _op31 == 87:
                                        _b45 = _stk0.pop()
                                        _a11 = _stk0.pop()
                                        _val41 = _stk0.pop()
                                        _a11[_b45] = _val41
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op31 == 88:
                                    _val41 = list(_stk0.pop())
                                    if len(_val41) != _c0[_pc0 + 1]:
                                        raise ValueError('unpack mismatch')
                                    _stk0.extend(reversed(_val41))
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op31 < 90:
                                if _op31 == 89:
                                    _tmp44 = _c0[_pc0 + 1]
                                    _val41 = {}
                                    _q136 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp44)]
                                    for _q287, _q365 in reversed(_q136):
                                        _val41[_q365] = _q287
                                    _stk0.append(_val41)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op31 == 90:
                                _b45 = _stk0.pop()
                                _a11 = _stk0.pop()
                                _stk0.append(slice(_a11, _b45))
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op31 < 112:
                            if _op31 < 97:
                                if _op31 == 96:
                                    _stk0.append(iter(_stk0.pop()))
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 == 97:
                                _val41 = next(_stk0[-1], _sent23)
                                if _val41 is _sent23:
                                    _stk0.pop()
                                    _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                else:
                                    _stk0.append(_val41)
                                    _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op31 < 120:
                            if _op31 == 112:
                                return _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op31 == 120:
                            _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op31 < 132:
                        if _op31 < 128:
                            if _op31 < 122:
                                if _op31 == 121:
                                    _eh0.pop()
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op31 < 123:
                                if _op31 == 122:
                                    _tmp44 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                    _c0[_tmp44] ^= _c0[_pc0 + 3] ^ _mb0
                                    _pc0 += 4
                                else:
                                    _pc0 += 1
                            elif _op31 == 123:
                                raise _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op31 < 130:
                            if _op31 < 129:
                                if _op31 == 128:
                                    _tmp44 = _loc92[_c0[_pc0 + 2]]
                                    if _tmp44 is _unb75:
                                        raise UnboundLocalError('cannot access local variable')
                                    _regs0[_c0[_pc0 + 1]] = _tmp44
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op31 == 129:
                                _loc92[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op31 < 131:
                            if _op31 == 130:
                                _stk0.append(_regs0[_c0[_pc0 + 1]])
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op31 == 131:
                            _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op31 < 148:
                        if _op31 < 144:
                            if _op31 < 134:
                                if _op31 == 132:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op31 == 134:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op31 < 145:
                            if _op31 == 144:
                                _shared59[_c0[_pc0 + 1]].append(_stk0.pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op31 == 145:
                            _stk0.append(_shared59[_c0[_pc0 + 1]].pop())
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op31 < 161:
                        if _op31 < 160:
                            if _op31 == 148:
                                _pc0 += 1
                                break
                            else:
                                _pc0 += 1
                        elif _op31 == 160:
                            _loc92[_c0[_pc0 + 2]] = _consts47[_c0[_pc0 + 1]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op31 < 255:
                        if _op31 == 161:
                            _stk0.append(_stk0[-1])
                            _loc92[_c0[_pc0 + 1]] = _stk0.pop()
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op31 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        elif _seg_vm24 == 1:
            _ic1 = 0
            while _pc1 < len(_c1):
                try:
                    _ic1 += 1
                    _op31 = _ot1[_c1[_pc1] & 255]
                    if _op31 == 1:
                        _stk1.append(_consts47[_c1[_pc1 + 1]])
                        _pc1 += 2
                    elif _op31 == 2:
                        _tmp44 = _loc92[_c1[_pc1 + 1]]
                        if _tmp44 is _unb75:
                            raise UnboundLocalError('cannot access local variable')
                        _stk1.append(_tmp44)
                        _pc1 += 2
                    elif _op31 == 3:
                        _loc92[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op31 == 4:
                        _tmp44 = _names68[_c1[_pc1 + 1]]
                        if _tmp44 in _gl99:
                            _stk1.append(_gl99[_tmp44])
                        elif _tmp44 in _bi42:
                            _stk1.append(_bi42[_tmp44])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp44)
                        _pc1 += 2
                    elif _op31 == 5:
                        _gl99[_names68[_c1[_pc1 + 1]]] = _stk1.pop()
                        _pc1 += 2
                    elif _op31 == 6:
                        _stk1.append(_stk1[-1])
                        _pc1 += 1
                    elif _op31 == 7:
                        _stk1.pop()
                        _pc1 += 1
                    elif _op31 == 8:
                        _stk1[-1], _stk1[-2] = (_stk1[-2], _stk1[-1])
                        _pc1 += 1
                    elif _op31 == 16:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 + _b45)
                        _pc1 += 1
                    elif _op31 == 17:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 - _b45)
                        _pc1 += 1
                    elif _op31 == 18:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 * _b45)
                        _pc1 += 1
                    elif _op31 == 19:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 % _b45)
                        _pc1 += 1
                    elif _op31 == 20:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 // _b45)
                        _pc1 += 1
                    elif _op31 == 21:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 ** _b45)
                        _pc1 += 1
                    elif _op31 == 22:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 ^ _b45)
                        _pc1 += 1
                    elif _op31 == 23:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 & _b45)
                        _pc1 += 1
                    elif _op31 == 24:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 | _b45)
                        _pc1 += 1
                    elif _op31 == 25:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 << _b45)
                        _pc1 += 1
                    elif _op31 == 26:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 >> _b45)
                        _pc1 += 1
                    elif _op31 == 32:
                        _stk1.append(-_stk1.pop())
                        _pc1 += 1
                    elif _op31 == 33:
                        _stk1.append(~_stk1.pop())
                        _pc1 += 1
                    elif _op31 == 34:
                        _stk1.append(not _stk1.pop())
                        _pc1 += 1
                    elif _op31 == 48:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 == _b45)
                        _pc1 += 1
                    elif _op31 == 49:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 != _b45)
                        _pc1 += 1
                    elif _op31 == 50:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 < _b45)
                        _pc1 += 1
                    elif _op31 == 51:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 > _b45)
                        _pc1 += 1
                    elif _op31 == 52:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 <= _b45)
                        _pc1 += 1
                    elif _op31 == 53:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 >= _b45)
                        _pc1 += 1
                    elif _op31 == 54:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 is _b45)
                        _pc1 += 1
                    elif _op31 == 55:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 is not _b45)
                        _pc1 += 1
                    elif _op31 == 56:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11 in _b45)
                        _pc1 += 1
                    elif _op31 == 64:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                    elif _op31 == 65:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if _stk1.pop() else _pc1 + 3
                    elif _op31 == 66:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if not _stk1.pop() else _pc1 + 3
                    elif _op31 == 80:
                        _tmp44 = _c1[_pc1 + 1]
                        if _tmp44:
                            _val41 = _stk1[-_tmp44:]
                            del _stk1[-_tmp44:]
                        else:
                            _val41 = []
                        _stk1.append(_stk1.pop()(*_val41))
                        _pc1 += 2
                    elif _op31 == 81:
                        _stk1.append(getattr(_stk1.pop(), _names68[_c1[_pc1 + 1]]))
                        _pc1 += 2
                    elif _op31 == 82:
                        _val41 = _stk1.pop()
                        setattr(_stk1.pop(), _names68[_c1[_pc1 + 1]], _val41)
                        _pc1 += 2
                    elif _op31 == 83:
                        _tmp44 = _c1[_pc1 + 2]
                        _val41 = [_stk1.pop() for _ in range(_tmp44)][::-1]
                        _stk1.append(getattr(_stk1.pop(), _names68[_c1[_pc1 + 1]])(*_val41))
                        _pc1 += 3
                    elif _op31 == 84:
                        _tmp44 = _c1[_pc1 + 1]
                        if _tmp44:
                            _val41 = _stk1[-_tmp44:]
                            del _stk1[-_tmp44:]
                        else:
                            _val41 = []
                        _stk1.append(_val41)
                        _pc1 += 2
                    elif _op31 == 85:
                        _tmp44 = _c1[_pc1 + 1]
                        if _tmp44:
                            _val41 = tuple(_stk1[-_tmp44:])
                            del _stk1[-_tmp44:]
                        else:
                            _val41 = ()
                        _stk1.append(_val41)
                        _pc1 += 2
                    elif _op31 == 86:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(_a11[_b45])
                        _pc1 += 1
                    elif _op31 == 87:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _val41 = _stk1.pop()
                        _a11[_b45] = _val41
                        _pc1 += 1
                    elif _op31 == 88:
                        _val41 = list(_stk1.pop())
                        if len(_val41) != _c1[_pc1 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk1.extend(reversed(_val41))
                        _pc1 += 2
                    elif _op31 == 89:
                        _tmp44 = _c1[_pc1 + 1]
                        _val41 = {}
                        _q136 = [(_stk1.pop(), _stk1.pop()) for _ in range(_tmp44)]
                        for _q287, _q365 in reversed(_q136):
                            _val41[_q365] = _q287
                        _stk1.append(_val41)
                        _pc1 += 2
                    elif _op31 == 90:
                        _b45 = _stk1.pop()
                        _a11 = _stk1.pop()
                        _stk1.append(slice(_a11, _b45))
                        _pc1 += 1
                    elif _op31 == 96:
                        _stk1.append(iter(_stk1.pop()))
                        _pc1 += 1
                    elif _op31 == 97:
                        _val41 = next(_stk1[-1], _sent23)
                        if _val41 is _sent23:
                            _stk1.pop()
                            _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                        else:
                            _stk1.append(_val41)
                            _pc1 += 3
                    elif _op31 == 112:
                        return _stk1.pop()
                    elif _op31 == 120:
                        _eh1.append(_c1[_pc1 + 1] | _c1[_pc1 + 2] << 8)
                        _pc1 += 3
                    elif _op31 == 121:
                        _eh1.pop()
                        _pc1 += 1
                    elif _op31 == 122:
                        _tmp44 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                        _c1[_tmp44] ^= _c1[_pc1 + 3] ^ _mb1
                        _pc1 += 4
                    elif _op31 == 123:
                        raise _stk1.pop()
                    elif _op31 == 128:
                        _tmp44 = _loc92[_c1[_pc1 + 2]]
                        if _tmp44 is _unb75:
                            raise UnboundLocalError('cannot access local variable')
                        _regs1[_c1[_pc1 + 1]] = _tmp44
                        _pc1 += 3
                    elif _op31 == 129:
                        _loc92[_c1[_pc1 + 2]] = _regs1[_c1[_pc1 + 1]]
                        _pc1 += 3
                    elif _op31 == 130:
                        _stk1.append(_regs1[_c1[_pc1 + 1]])
                        _pc1 += 2
                    elif _op31 == 131:
                        _regs1[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op31 == 132:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op31 == 133:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] + _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op31 == 134:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] - _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op31 == 144:
                        _shared59[_c1[_pc1 + 1]].append(_stk1.pop())
                        _pc1 += 2
                    elif _op31 == 145:
                        _stk1.append(_shared59[_c1[_pc1 + 1]].pop())
                        _pc1 += 2
                    elif _op31 == 148:
                        _pc1 += 1
                        break
                    elif _op31 == 160:
                        _loc92[_c1[_pc1 + 2]] = _consts47[_c1[_pc1 + 1]]
                        _pc1 += 3
                    elif _op31 == 161:
                        _stk1.append(_stk1[-1])
                        _loc92[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op31 == 254:
                        _pc1 += 1
                    elif _op31 == 255:
                        return _stk1[-1] if _stk1 else None
                except Exception as _exc:
                    if _eh1:
                        _pc1 = _eh1.pop()
                        _stk1.append(_exc)
                    else:
                        raise
        elif _seg_vm24 == 2:
            _ic2 = 0
            while _pc2 < len(_c2):
                try:
                    _ic2 += 1
                    _op31 = _ot2[_c2[_pc2] & 255]
                    if _op31 == 1:
                        _stk2.append(_consts47[_c2[_pc2 + 1]])
                        _pc2 += 2
                    elif _op31 == 2:
                        _tmp44 = _loc92[_c2[_pc2 + 1]]
                        if _tmp44 is _unb75:
                            raise UnboundLocalError('cannot access local variable')
                        _stk2.append(_tmp44)
                        _pc2 += 2
                    elif _op31 == 3:
                        _loc92[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op31 == 4:
                        _tmp44 = _names68[_c2[_pc2 + 1]]
                        if _tmp44 in _gl99:
                            _stk2.append(_gl99[_tmp44])
                        elif _tmp44 in _bi42:
                            _stk2.append(_bi42[_tmp44])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp44)
                        _pc2 += 2
                    elif _op31 == 5:
                        _gl99[_names68[_c2[_pc2 + 1]]] = _stk2.pop()
                        _pc2 += 2
                    elif _op31 == 6:
                        _stk2.append(_stk2[-1])
                        _pc2 += 1
                    elif _op31 == 7:
                        _stk2.pop()
                        _pc2 += 1
                    elif _op31 == 8:
                        _stk2[-1], _stk2[-2] = (_stk2[-2], _stk2[-1])
                        _pc2 += 1
                    elif _op31 == 16:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 + _b45)
                        _pc2 += 1
                    elif _op31 == 17:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 - _b45)
                        _pc2 += 1
                    elif _op31 == 18:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 * _b45)
                        _pc2 += 1
                    elif _op31 == 19:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 % _b45)
                        _pc2 += 1
                    elif _op31 == 20:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 // _b45)
                        _pc2 += 1
                    elif _op31 == 21:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 ** _b45)
                        _pc2 += 1
                    elif _op31 == 22:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 ^ _b45)
                        _pc2 += 1
                    elif _op31 == 23:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 & _b45)
                        _pc2 += 1
                    elif _op31 == 24:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 | _b45)
                        _pc2 += 1
                    elif _op31 == 25:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 << _b45)
                        _pc2 += 1
                    elif _op31 == 26:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 >> _b45)
                        _pc2 += 1
                    elif _op31 == 32:
                        _stk2.append(-_stk2.pop())
                        _pc2 += 1
                    elif _op31 == 33:
                        _stk2.append(~_stk2.pop())
                        _pc2 += 1
                    elif _op31 == 34:
                        _stk2.append(not _stk2.pop())
                        _pc2 += 1
                    elif _op31 == 48:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 == _b45)
                        _pc2 += 1
                    elif _op31 == 49:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 != _b45)
                        _pc2 += 1
                    elif _op31 == 50:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 < _b45)
                        _pc2 += 1
                    elif _op31 == 51:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 > _b45)
                        _pc2 += 1
                    elif _op31 == 52:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 <= _b45)
                        _pc2 += 1
                    elif _op31 == 53:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 >= _b45)
                        _pc2 += 1
                    elif _op31 == 54:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 is _b45)
                        _pc2 += 1
                    elif _op31 == 55:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 is not _b45)
                        _pc2 += 1
                    elif _op31 == 56:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11 in _b45)
                        _pc2 += 1
                    elif _op31 == 64:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                    elif _op31 == 65:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if _stk2.pop() else _pc2 + 3
                    elif _op31 == 66:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if not _stk2.pop() else _pc2 + 3
                    elif _op31 == 80:
                        _tmp44 = _c2[_pc2 + 1]
                        if _tmp44:
                            _val41 = _stk2[-_tmp44:]
                            del _stk2[-_tmp44:]
                        else:
                            _val41 = []
                        _stk2.append(_stk2.pop()(*_val41))
                        _pc2 += 2
                    elif _op31 == 81:
                        _stk2.append(getattr(_stk2.pop(), _names68[_c2[_pc2 + 1]]))
                        _pc2 += 2
                    elif _op31 == 82:
                        _val41 = _stk2.pop()
                        setattr(_stk2.pop(), _names68[_c2[_pc2 + 1]], _val41)
                        _pc2 += 2
                    elif _op31 == 83:
                        _tmp44 = _c2[_pc2 + 2]
                        _val41 = [_stk2.pop() for _ in range(_tmp44)][::-1]
                        _stk2.append(getattr(_stk2.pop(), _names68[_c2[_pc2 + 1]])(*_val41))
                        _pc2 += 3
                    elif _op31 == 84:
                        _tmp44 = _c2[_pc2 + 1]
                        if _tmp44:
                            _val41 = _stk2[-_tmp44:]
                            del _stk2[-_tmp44:]
                        else:
                            _val41 = []
                        _stk2.append(_val41)
                        _pc2 += 2
                    elif _op31 == 85:
                        _tmp44 = _c2[_pc2 + 1]
                        if _tmp44:
                            _val41 = tuple(_stk2[-_tmp44:])
                            del _stk2[-_tmp44:]
                        else:
                            _val41 = ()
                        _stk2.append(_val41)
                        _pc2 += 2
                    elif _op31 == 86:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(_a11[_b45])
                        _pc2 += 1
                    elif _op31 == 87:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _val41 = _stk2.pop()
                        _a11[_b45] = _val41
                        _pc2 += 1
                    elif _op31 == 88:
                        _val41 = list(_stk2.pop())
                        if len(_val41) != _c2[_pc2 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk2.extend(reversed(_val41))
                        _pc2 += 2
                    elif _op31 == 89:
                        _tmp44 = _c2[_pc2 + 1]
                        _val41 = {}
                        _q136 = [(_stk2.pop(), _stk2.pop()) for _ in range(_tmp44)]
                        for _q287, _q365 in reversed(_q136):
                            _val41[_q365] = _q287
                        _stk2.append(_val41)
                        _pc2 += 2
                    elif _op31 == 90:
                        _b45 = _stk2.pop()
                        _a11 = _stk2.pop()
                        _stk2.append(slice(_a11, _b45))
                        _pc2 += 1
                    elif _op31 == 96:
                        _stk2.append(iter(_stk2.pop()))
                        _pc2 += 1
                    elif _op31 == 97:
                        _val41 = next(_stk2[-1], _sent23)
                        if _val41 is _sent23:
                            _stk2.pop()
                            _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                        else:
                            _stk2.append(_val41)
                            _pc2 += 3
                    elif _op31 == 112:
                        return _stk2.pop()
                    elif _op31 == 120:
                        _eh2.append(_c2[_pc2 + 1] | _c2[_pc2 + 2] << 8)
                        _pc2 += 3
                    elif _op31 == 121:
                        _eh2.pop()
                        _pc2 += 1
                    elif _op31 == 122:
                        _tmp44 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                        _c2[_tmp44] ^= _c2[_pc2 + 3] ^ _mb2
                        _pc2 += 4
                    elif _op31 == 123:
                        raise _stk2.pop()
                    elif _op31 == 128:
                        _tmp44 = _loc92[_c2[_pc2 + 2]]
                        if _tmp44 is _unb75:
                            raise UnboundLocalError('cannot access local variable')
                        _regs2[_c2[_pc2 + 1]] = _tmp44
                        _pc2 += 3
                    elif _op31 == 129:
                        _loc92[_c2[_pc2 + 2]] = _regs2[_c2[_pc2 + 1]]
                        _pc2 += 3
                    elif _op31 == 130:
                        _stk2.append(_regs2[_c2[_pc2 + 1]])
                        _pc2 += 2
                    elif _op31 == 131:
                        _regs2[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op31 == 132:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op31 == 133:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] + _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op31 == 134:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] - _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op31 == 144:
                        _shared59[_c2[_pc2 + 1]].append(_stk2.pop())
                        _pc2 += 2
                    elif _op31 == 145:
                        _stk2.append(_shared59[_c2[_pc2 + 1]].pop())
                        _pc2 += 2
                    elif _op31 == 148:
                        _pc2 += 1
                        break
                    elif _op31 == 160:
                        _loc92[_c2[_pc2 + 2]] = _consts47[_c2[_pc2 + 1]]
                        _pc2 += 3
                    elif _op31 == 161:
                        _stk2.append(_stk2[-1])
                        _loc92[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op31 == 254:
                        _pc2 += 1
                    elif _op31 == 255:
                        return _stk2[-1] if _stk2 else None
                except Exception as _exc:
                    if _eh2:
                        _pc2 = _eh2.pop()
                        _stk2.append(_exc)
                    else:
                        raise
        if len(_loc92) != 5:
            return None
        _si37 += 1
    if _si37 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def get_sol(a, b):
    return _vm117921429(a, b)
if __name__ == _sd(b'|\xcd\xb4\xaf\xad\x7f\x1d@', b'#\x92\xd9\xce\xc4\x11B\x1f').decode('utf-8'):
    a = randint(1, 10)
    print(_sd(b'7\xa6\x18\x15\xc8N', b'\x7f\xc3ty\xa7b').decode('utf-8'), end=_sd(b'\xea', b'\xca').decode('utf-8'))
    print(f'the solution is {get_sol(randint(40, 140), randint(40, 140)) + a}.')