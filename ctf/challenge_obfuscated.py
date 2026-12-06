__b0__ = __builtins__.__dict__ if hasattr(__builtins__, '__dict__') else __builtins__
__b0__['__import__']('sys').setrecursionlimit(__b0__['max'](__b0__['__import__']('sys').getrecursionlimit(), 4000))

def _sd(d, k):
    X1 = __b0__
    return X1['bytes']([X2 ^ X3 for X2, X3 in X1['zip'](d, k)])

def _xn343435422(_cs99):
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
    _r15 = (((_cs99[1] * 5 & 18446744073709551615) << 7 | (_cs99[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp15 = _cs99[1] << 17 & 18446744073709551615
    _cs99[2] ^= _cs99[0]
    _cs99[3] ^= _cs99[1]
    _cs99[1] ^= _cs99[2]
    _cs99[0] ^= _cs99[3]
    _cs99[2] ^= _tmp15
    _cs99[3] = (_cs99[3] << 45 | _cs99[3] >> 19) & 18446744073709551615
    return _r15

def _xd343435422(_v070, _v195, _k87):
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
    _delta64 = 2654435769
    _s34 = _delta64 * 32 & 4294967295
    for _ in range(32):
        _v195 = _v195 - ((_v070 << 4 ^ _v070 >> 5) + _v070 ^ _s34 + _k87[_s34 >> 11 & 3]) & 4294967295
        _s34 = _s34 - _delta64 & 4294967295
        _v070 = _v070 - ((_v195 << 4 ^ _v195 >> 5) + _v195 ^ _s34 + _k87[_s34 & 3]) & 4294967295
    return (_v070, _v195)
_ub343435422 = __b0__['object']()

def _cser343435422(_c):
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
            _add(_cser343435422(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init343435422():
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
        raise RecursionError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise RecursionError()
    _c1 = bytearray()
    _ek1 = (2215913857, 4118770059, 467305555, 2075187592)
    _ed1 = [251, 172, 123, 219, 98, 25, 241, 96, 214, 227, 89, 114, 178, 228, 204, 133, 212, 30, 16, 47, 24, 145, 28, 27, 203, 208, 249, 234, 22, 228, 26, 20, 39, 45, 130, 24, 215, 233, 250, 136, 43, 200, 243, 24, 55, 7, 179, 240, 60, 235, 255, 128, 69, 239, 173, 16, 170, 198, 229, 195, 119, 4, 75, 143, 153, 87, 117, 135, 194, 190, 160, 56, 145, 220, 196, 106, 130, 31, 56, 223, 219, 96, 108, 117, 176, 114, 4, 57, 55, 241, 91, 88, 57, 165, 97, 199, 200, 36, 252, 140, 181, 215, 45, 212, 249, 30, 156, 240, 127, 17, 1, 1, 63, 184, 83, 107, 77, 152, 109, 192, 38, 127, 164, 189, 244, 131, 88, 209, 99, 168, 182, 74, 255, 242, 148, 207, 255, 123, 57, 217, 230, 86, 236, 134]
    for _bi96 in range(0, len(_ed1), 8):
        _v070 = _ed1[_bi96] << 24 | _ed1[_bi96 + 1] << 16 | _ed1[_bi96 + 2] << 8 | _ed1[_bi96 + 3]
        _v195 = _ed1[_bi96 + 4] << 24 | _ed1[_bi96 + 5] << 16 | _ed1[_bi96 + 6] << 8 | _ed1[_bi96 + 7]
        _v070, _v195 = _xd343435422(_v070, _v195, _ek1)
        _c1.extend([_v070 >> 24 & 255, _v070 >> 16 & 255, _v070 >> 8 & 255, _v070 & 255, _v195 >> 24 & 255, _v195 >> 16 & 255, _v195 >> 8 & 255, _v195 & 255])
    _c1 = _c1[:137]
    _cz1 = bytearray(_c1)
    for _mp in [(3, 102), (7, 110), (11, 121)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz1)) or (_mp[1] >= len(_cz1)):
            raise RecursionError()
        _cz1[_mp[0]] = 0
        _cz1[_mp[1]] = 0
    _iv1 = __b0__['__import__']('hmac').new(b'\x05_A\xef\xd1N\x8f\xdd\xb6My\xa0D\xdc\xd7yCpc!k\xa8\x84\xa2\xa2\x8e\xd1K\x12\xd1\x99*', bytes([1]) + bytes(_cz1), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv1, b'\x89\xf0\x12\xb4\x10\xfd<)\xe8\xf1\xae\xef\xee\xe8\xee\xee/SxR\xad\xfe\xa5\x19\xd1qm.\xb1a\xb0\xd8'):
        raise RecursionError()
    _mb1 = _iv1[0] % 255 + 1
    _cs1 = [w ^ int.from_bytes(_iv1[:8], 'little') for w in [3436877907179064599, 9681279272112246860, 4666361221654750864, 18036460607012100016]]
    for _bi96 in range(len(_c1)):
        _c1[_bi96] ^= _xn343435422(_cs1) & 255
    _c0 = bytearray()
    _ek0 = (78219819, 2960604080, 3294776809, 2695194940)
    _ed0 = [7, 223, 142, 226, 66, 93, 207, 140, 235, 151, 13, 82, 86, 162, 141, 45, 165, 5, 108, 9, 108, 95, 191, 216, 60, 18, 34, 176, 20, 163, 101, 176]
    for _bi96 in range(0, len(_ed0), 8):
        _v070 = _ed0[_bi96] << 24 | _ed0[_bi96 + 1] << 16 | _ed0[_bi96 + 2] << 8 | _ed0[_bi96 + 3]
        _v195 = _ed0[_bi96 + 4] << 24 | _ed0[_bi96 + 5] << 16 | _ed0[_bi96 + 6] << 8 | _ed0[_bi96 + 7]
        _v070, _v195 = _xd343435422(_v070, _v195, _ek0)
        _c0.extend([_v070 >> 24 & 255, _v070 >> 16 & 255, _v070 >> 8 & 255, _v070 & 255, _v195 >> 24 & 255, _v195 >> 16 & 255, _v195 >> 8 & 255, _v195 & 255])
    _c0 = _c0[:28]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 21), (7, 22), (11, 25)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise RecursionError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'\x05_A\xef\xd1N\x8f\xdd\xb6My\xa0D\xdc\xd7yCpc!k\xa8\x84\xa2\xa2\x8e\xd1K\x12\xd1\x99*', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'\xcb\x95\xad1\xc4\xd9\x1d\xa7_\xc5J\xa4x\xdb2\xb6\x9f\xc7_yl\x01\xe4\xcb~{\x8cd9Og\xf3'):
        raise RecursionError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [6216692442214100058, 7418353820654242431, 15764954785237954323, 5388494605681020455]]
    for _bi96 in range(len(_c0)):
        _c0[_bi96] ^= _xn343435422(_cs0) & 255
    _c3 = bytearray()
    _ek3 = (3266449826, 758358620, 3858728617, 2689867919)
    _ed3 = [2, 135, 102, 144, 90, 40, 199, 155, 255, 211, 243, 158, 66, 206, 88, 224, 108, 43, 107, 138, 24, 5, 30, 21]
    for _bi96 in range(0, len(_ed3), 8):
        _v070 = _ed3[_bi96] << 24 | _ed3[_bi96 + 1] << 16 | _ed3[_bi96 + 2] << 8 | _ed3[_bi96 + 3]
        _v195 = _ed3[_bi96 + 4] << 24 | _ed3[_bi96 + 5] << 16 | _ed3[_bi96 + 6] << 8 | _ed3[_bi96 + 7]
        _v070, _v195 = _xd343435422(_v070, _v195, _ek3)
        _c3.extend([_v070 >> 24 & 255, _v070 >> 16 & 255, _v070 >> 8 & 255, _v070 & 255, _v195 >> 24 & 255, _v195 >> 16 & 255, _v195 >> 8 & 255, _v195 & 255])
    _c2 = bytearray()
    _ek2 = (906712373, 1086755784, 1276018370, 91163573)
    _ed2 = [27, 123, 75, 62, 188, 23, 149, 205, 216, 239, 136, 209, 3, 46, 125, 250, 208, 161, 219, 240, 124, 171, 46, 144, 225, 93, 88, 24, 228, 63, 19, 17]
    for _bi96 in range(0, len(_ed2), 8):
        _v070 = _ed2[_bi96] << 24 | _ed2[_bi96 + 1] << 16 | _ed2[_bi96 + 2] << 8 | _ed2[_bi96 + 3]
        _v195 = _ed2[_bi96 + 4] << 24 | _ed2[_bi96 + 5] << 16 | _ed2[_bi96 + 6] << 8 | _ed2[_bi96 + 7]
        _v070, _v195 = _xd343435422(_v070, _v195, _ek2)
        _c2.extend([_v070 >> 24 & 255, _v070 >> 16 & 255, _v070 >> 8 & 255, _v070 & 255, _v195 >> 24 & 255, _v195 >> 16 & 255, _v195 >> 8 & 255, _v195 & 255])
    _c2 = _c2[:31]
    _cz2 = bytearray(_c2)
    for _mp in [(3, 23), (7, 24), (11, 27), (15, 29)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz2)) or (_mp[1] >= len(_cz2)):
            raise RecursionError()
        _cz2[_mp[0]] = 0
        _cz2[_mp[1]] = 0
    _iv2 = __b0__['__import__']('hmac').new(b'\x05_A\xef\xd1N\x8f\xdd\xb6My\xa0D\xdc\xd7yCpc!k\xa8\x84\xa2\xa2\x8e\xd1K\x12\xd1\x99*', bytes([2]) + bytes(_cz2), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv2, b'\x0e\xfc\x1b\xedq4\xdckA\x90\xae\xaa{~\x9c\xd5\xb8\x00\x0b\x80\xc6u\xc7\x83/?{\xab)\xe2K\x95'):
        raise RecursionError()
    _mb2 = _iv2[0] % 255 + 1
    _cs2 = [w ^ int.from_bytes(_iv2[:8], 'little') for w in [12550955281017005123, 13163922833234621886, 6760932440814461930, 16943718055781404353]]
    for _bi96 in range(len(_c2)):
        _c2[_bi96] ^= _xn343435422(_cs2) & 255
    _ot0 = [45, 240, 34, 83, 11, 127, 133, 254, 50, 48, 142, 183, 60, 112, 162, 43, 24, 106, 23, 113, 95, 94, 16, 242, 6, 144, 202, 252, 209, 224, 1, 80, 88, 46, 203, 218, 158, 98, 15, 222, 246, 38, 42, 180, 192, 151, 175, 51, 37, 39, 188, 143, 208, 36, 135, 101, 29, 104, 221, 253, 68, 187, 100, 86, 245, 220, 243, 111, 73, 164, 129, 193, 117, 122, 167, 234, 140, 20, 65, 93, 41, 182, 40, 89, 28, 4, 251, 225, 130, 189, 132, 169, 123, 255, 85, 206, 168, 160, 238, 137, 154, 165, 146, 67, 241, 78, 177, 97, 179, 131, 163, 248, 52, 2, 228, 199, 0, 32, 247, 56, 12, 30, 191, 54, 157, 7, 147, 69, 121, 141, 181, 195, 108, 26, 61, 198, 74, 173, 55, 149, 72, 81, 233, 22, 207, 64, 9, 176, 8, 170, 99, 3, 82, 134, 211, 128, 244, 63, 174, 205, 110, 115, 21, 201, 184, 125, 217, 103, 232, 13, 109, 166, 47, 138, 231, 120, 92, 75, 87, 194, 204, 59, 33, 25, 153, 156, 212, 236, 152, 237, 124, 178, 215, 14, 136, 200, 155, 114, 66, 5, 219, 172, 105, 186, 230, 223, 126, 77, 76, 91, 185, 213, 249, 44, 190, 90, 171, 145, 31, 71, 119, 102, 53, 235, 139, 96, 161, 150, 58, 57, 148, 116, 79, 214, 159, 239, 17, 49, 107, 196, 226, 197, 35, 118, 62, 229, 210, 216, 70, 250, 18, 27, 227, 19, 84, 10]
    _hm0 = [(51, '_hf0_0'), (18, '_hf0_1'), (133, '_hf0_2')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'\xbeM\x1cF\xa8_\x04\xc9\xbb\xe0h\xd6FA\x14H'[j % 16] for j, b in enumerate([218, 40, 122, 102, 247, 55, 98, 249, 228, 208, 64, 165, 106, 45, 56, 43, 146, 35, 48, 33, 132, 59, 40, 185, 151, 146, 68, 190, 106, 35, 56, 61, 151, 119, 22, 102, 202, 98, 119, 231, 203, 143, 24, 254, 111, 122, 117, 117, 205, 99, 108, 41, 216, 119, 45, 242, 200, 206, 9, 166, 54, 36, 122, 44, 150, 44, 34, 36, 129, 100, 118, 172, 207, 149, 26, 184, 102, 49, 63, 121, 180, 41, 121, 32, 136, 0, 108, 175, 139, 191, 89, 254, 53, 109, 120, 100, 221, 97, 114, 106, 207, 115, 96, 229, 203, 204, 26, 250, 46, 109, 118, 100, 203, 100, 38, 76, 136, 61, 57, 186, 149, 144, 7, 166, 110, 104, 47, 41, 131, 62, 50, 54, 199, 47, 44, 224, 128, 147, 70, 183, 54, 49, 113, 38, 218, 101, 125, 108, 202, 118, 63, 187, 222, 148, 29, 164, 40, 97, 100, 99, 143, 71, 120, 35, 206, 127, 91, 161, 221, 208, 55, 228, 110, 50, 56, 36, 146, 46, 48, 40, 132, 56, 40, 173, 151, 144, 68, 164, 106, 41, 56, 42, 146, 56, 53, 124, 162, 127, 118, 146, 223, 187, 24, 253, 119, 28, 73, 117, 204, 22, 120, 29, 216, 116, 53, 148, 230, 203, 26, 141, 34, 26, 100, 99, 140, 16, 65, 125, 218, 58, 112, 188, 201, 142, 72, 166, 109, 114, 30])))
    _ot1 = [4, 169, 235, 127, 85, 17, 143, 40, 29, 159, 228, 93, 200, 65, 181, 201, 12, 195, 27, 51, 35, 102, 48, 211, 140, 94, 171, 9, 2, 49, 225, 187, 148, 153, 11, 32, 243, 147, 111, 162, 71, 192, 60, 19, 138, 68, 75, 84, 64, 74, 54, 89, 61, 6, 37, 142, 20, 193, 214, 131, 139, 150, 100, 205, 50, 109, 26, 174, 63, 39, 70, 66, 43, 53, 104, 239, 105, 101, 227, 154, 194, 189, 38, 247, 81, 252, 3, 42, 106, 78, 173, 217, 224, 242, 1, 212, 97, 254, 87, 69, 145, 232, 96, 151, 14, 170, 207, 185, 186, 55, 166, 157, 41, 172, 46, 126, 28, 206, 230, 129, 59, 92, 246, 141, 7, 180, 76, 132, 23, 190, 13, 215, 184, 77, 251, 240, 137, 119, 245, 22, 47, 107, 152, 221, 82, 229, 219, 120, 56, 208, 163, 204, 62, 255, 168, 122, 86, 114, 253, 91, 117, 176, 25, 112, 164, 24, 8, 178, 196, 15, 98, 250, 220, 177, 124, 222, 45, 80, 165, 21, 58, 234, 161, 188, 10, 52, 237, 33, 118, 57, 79, 31, 73, 136, 5, 115, 135, 191, 95, 210, 116, 218, 158, 156, 183, 90, 179, 88, 130, 160, 83, 133, 121, 44, 182, 198, 103, 36, 0, 241, 18, 197, 209, 202, 231, 233, 128, 34, 125, 16, 175, 216, 236, 144, 249, 30, 226, 99, 203, 199, 238, 149, 167, 113, 248, 244, 108, 155, 223, 146, 72, 110, 134, 123, 67, 213]
    _hm1 = [(22, '_hf1_0'), (50, '_hf1_1'), (254, '_hf1_2'), (7, '_hf1_3')]
    _ns1 = {}
    _ns1['__builtins__'] = __b0__
    _hs1 = bytes((b ^ b'W\xcf\x1c\x9c2\xb5\xc2\x05\xd3\xf4m\xf2h#\xe1\xe6'[j % 16] for j, b in enumerate([51, 170, 122, 188, 109, 221, 164, 52, 140, 196, 69, 129, 68, 79, 205, 133, 123, 161, 48, 251, 30, 209, 238, 117, 255, 134, 65, 154, 68, 65, 205, 147, 126, 245, 22, 188, 80, 136, 177, 43, 163, 155, 29, 218, 65, 24, 128, 219, 36, 225, 108, 243, 66, 157, 235, 62, 160, 218, 12, 130, 24, 70, 143, 130, 127, 174, 66, 254, 27, 142, 176, 96, 167, 129, 31, 156, 72, 83, 202, 215, 93, 171, 121, 250, 18, 234, 170, 99, 226, 171, 92, 218, 27, 15, 141, 202, 52, 227, 114, 176, 85, 153, 166, 41, 163, 216, 31, 222, 0, 15, 131, 202, 34, 230, 38, 150, 18, 215, 255, 118, 253, 132, 2, 130, 64, 10, 218, 135, 106, 188, 50, 236, 93, 197, 234, 44, 232, 135, 67, 147, 24, 83, 132, 136, 51, 231, 125, 160, 80, 156, 249, 119, 182, 128, 24, 128, 6, 3, 145, 205, 102, 197, 120, 249, 84, 149, 157, 109, 181, 197, 50, 192, 64, 80, 205, 138, 123, 172, 48, 242, 30, 210, 238, 97, 255, 132, 65, 128, 68, 75, 205, 132, 123, 186, 53, 166, 56, 149, 176, 96, 167, 129, 31, 156, 72, 83, 202, 215, 93, 171, 121, 250, 18, 234, 170, 99, 226, 171, 94, 218, 27, 15, 141, 202, 52, 227, 114, 176, 85, 153, 166, 41, 163, 216, 31, 222, 0, 15, 131, 202, 34, 230, 38, 150, 18, 198, 236, 117, 188, 132, 69, 219, 83, 81, 132, 146, 34, 189, 114, 188, 66, 158, 243, 15])))
    _ot2 = [72, 222, 123, 151, 156, 97, 170, 27, 147, 155, 200, 198, 148, 248, 14, 182, 9, 35, 124, 220, 199, 128, 219, 189, 11, 233, 84, 20, 8, 57, 47, 216, 126, 237, 213, 146, 135, 53, 185, 71, 206, 21, 43, 242, 26, 169, 0, 59, 46, 70, 138, 212, 66, 231, 37, 228, 111, 149, 102, 118, 157, 114, 211, 224, 243, 165, 109, 190, 61, 32, 80, 176, 183, 39, 38, 18, 64, 215, 7, 110, 255, 167, 83, 175, 197, 251, 202, 86, 106, 85, 186, 254, 87, 238, 45, 122, 205, 188, 192, 180, 74, 163, 154, 184, 91, 193, 159, 136, 100, 172, 52, 252, 166, 93, 108, 58, 88, 28, 15, 4, 68, 195, 164, 141, 105, 253, 1, 48, 2, 162, 150, 139, 232, 145, 130, 56, 34, 240, 65, 203, 76, 178, 44, 209, 67, 113, 223, 99, 77, 127, 161, 235, 104, 181, 217, 177, 134, 229, 174, 171, 239, 92, 60, 55, 40, 50, 246, 173, 144, 247, 19, 132, 179, 33, 41, 90, 121, 226, 31, 207, 5, 142, 143, 214, 49, 133, 125, 116, 112, 69, 107, 94, 244, 210, 13, 230, 160, 16, 89, 249, 10, 81, 73, 129, 194, 63, 191, 79, 103, 23, 101, 131, 204, 120, 245, 3, 201, 152, 22, 119, 153, 236, 12, 250, 36, 221, 54, 78, 25, 98, 17, 234, 96, 168, 208, 30, 137, 95, 241, 115, 196, 117, 6, 82, 227, 51, 225, 75, 29, 42, 62, 218, 140, 158, 24, 187]
    _hm2 = [(49, '_hf2_0'), (32, '_hf2_1'), (5, '_hf2_2')]
    _ns2 = {}
    _ns2['__builtins__'] = __b0__
    _hs2 = bytes((b ^ b'\x8f1\x82vH\xafBr\xbfy\xa2\xe2X4t\xba'[j % 16] for j, b in enumerate([235, 84, 228, 86, 23, 199, 36, 64, 224, 73, 138, 145, 116, 88, 88, 217, 163, 95, 174, 17, 100, 203, 110, 2, 147, 11, 142, 138, 116, 86, 88, 207, 166, 11, 136, 86, 42, 146, 49, 92, 207, 22, 210, 202, 113, 15, 21, 135, 252, 31, 242, 25, 56, 135, 107, 73, 204, 87, 195, 146, 40, 81, 26, 222, 167, 80, 163, 75, 42, 134, 121, 0, 218, 13, 215, 144, 54, 20, 4, 145, 190, 59, 230, 19, 46, 143, 29, 26, 217, 75, 253, 211, 112, 71, 88, 214, 163, 82, 174, 24, 100, 200, 110, 22, 147, 9, 142, 144, 116, 92, 88, 216, 163, 68, 171, 76, 66, 143, 49, 92, 222, 9, 210, 135, 54, 80, 92, 151, 252, 31, 242, 25, 56, 135, 107, 91, 132, 11, 199, 150, 45, 70, 26, 154, 255, 26, 179, 124, 44, 202, 36, 82, 224, 17, 196, 208, 7, 6, 92, 201, 163, 93, 174, 21, 100, 193, 110, 21, 147, 29, 142, 146, 116, 70, 88, 210, 163, 83, 174, 3, 97, 149, 72, 82, 216, 34, 204, 185, 60, 111, 4, 145, 190, 108, 223, 43, 117, 220, 108, 2, 208, 9, 138, 203, 99, 70, 17, 206, 250, 67, 236, 86, 56, 132, 112, 120])))
    _consts23 = [32, 1664, 2, 1, 23, 11, 3, 7, 10589756, 10589744, 671, 601, 4458, 4419, 52, 2638, 2572, 181, 7435361, 7435483, 4624, 4767, 14367969, 14367864, 22, 106, 3650, 3590, 102, 16, 3496, 3460, 30, 5, 111, 9177, 9029, 35, 3254, 3253, 8000, 7753, 161, 50, None]
    _names49 = ['N', 'Q', 'P', 'EXPECTED']
    _h = __b0__['__import__']('hmac').new(b'\xbd\xe7\x021\x12\x0c\xc55,\xa0v\xb6\x93\x8c\x07\x86\xd6\x9b\xb2S\x908\\\xd3hr\xb4\xf3\xd3\xc5\x88\xa8', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts23).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names49).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser343435422(_vm343435422.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'Disx\x82\xa9Hr\xd5\xa9\xafRR\xd3\xf4\xdf@\xe7\x0c\x1b\x90\xd3\xc7\xdb09x\xbaQ\xfa\xf9\x05'):
        raise RecursionError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {51: _ns0['_hf0_0'], 18: _ns0['_hf0_1'], 133: _ns0['_hf0_2']}
    exec(_hs1.decode(), _ns1)
    _dh1 = {22: _ns1['_hf1_0'], 50: _ns1['_hf1_1'], 254: _ns1['_hf1_2'], 7: _ns1['_hf1_3']}
    exec(_hs2.decode(), _ns2)
    _dh2 = {49: _ns2['_hf2_0'], 32: _ns2['_hf2_1'], 5: _ns2['_hf2_2']}
    return ([bytes(_c0), bytes(_c1), bytes(_c2)], [_ot0, _ot1, _ot2], [_dh0, _dh1, _dh2], _consts23, _names49, [_mb0, _mb1, _mb2])
_vcf343435422 = [None]

def _vm343435422(*_a19):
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
        raise RecursionError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise RecursionError()
    _sent45 = object()
    _unb94 = _ub343435422
    if _vcf343435422[0] is None:
        _vcf343435422[0] = _init343435422()
    _cb, _ots, _dhs, _consts23, _names49, _mbs = _vcf343435422[0]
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
    _shared13 = [[] for _ in range(2)]
    _loc91 = list(_a19[:0]) + [_unb94] * 0
    _gl40 = __b0__['globals']()
    _bi96 = __b0__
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
    _segs = [(0, 1), (2, 1), (0, 1), (1, 1), (2, 1)]
    _si63 = 0
    for _seg_vm22, _seg_n74 in _segs:
        if _seg_vm22 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op69 = _ot0[_c0[_pc0] & 255]
                    if _op69 in _dh0:
                        _pc0 = _dh0[_op69](_stk0, _loc91, _consts23, _names49, _gl40, _c0, _pc0, _regs0, _shared13, _bi96, _unb94)
                        continue
                    if _op69 == 1:
                        _stk0.append(_consts23[_c0[_pc0 + 1]])
                        _pc0 += 2
                    elif _op69 == 2:
                        _tmp15 = _loc91[_c0[_pc0 + 1]]
                        if _tmp15 is _unb94:
                            raise UnboundLocalError('cannot access local variable')
                        _stk0.append(_tmp15)
                        _pc0 += 2
                    elif _op69 == 3:
                        _loc91[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op69 == 4:
                        _tmp15 = _names49[_c0[_pc0 + 1]]
                        if _tmp15 in _gl40:
                            _stk0.append(_gl40[_tmp15])
                        elif _tmp15 in _bi96:
                            _stk0.append(_bi96[_tmp15])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp15)
                        _pc0 += 2
                    elif _op69 == 5:
                        _gl40[_names49[_c0[_pc0 + 1]]] = _stk0.pop()
                        _pc0 += 2
                    elif _op69 == 6:
                        _stk0.append(_stk0[-1])
                        _pc0 += 1
                    elif _op69 == 7:
                        _stk0.pop()
                        _pc0 += 1
                    elif _op69 == 8:
                        _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                        _pc0 += 1
                    elif _op69 == 16:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 + _b79)
                        _pc0 += 1
                    elif _op69 == 17:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 - _b79)
                        _pc0 += 1
                    elif _op69 == 19:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 % _b79)
                        _pc0 += 1
                    elif _op69 == 20:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 // _b79)
                        _pc0 += 1
                    elif _op69 == 21:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 ** _b79)
                        _pc0 += 1
                    elif _op69 == 22:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 ^ _b79)
                        _pc0 += 1
                    elif _op69 == 23:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 & _b79)
                        _pc0 += 1
                    elif _op69 == 24:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 | _b79)
                        _pc0 += 1
                    elif _op69 == 25:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 << _b79)
                        _pc0 += 1
                    elif _op69 == 26:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 >> _b79)
                        _pc0 += 1
                    elif _op69 == 32:
                        _stk0.append(-_stk0.pop())
                        _pc0 += 1
                    elif _op69 == 33:
                        _stk0.append(~_stk0.pop())
                        _pc0 += 1
                    elif _op69 == 34:
                        _stk0.append(not _stk0.pop())
                        _pc0 += 1
                    elif _op69 == 48:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 == _b79)
                        _pc0 += 1
                    elif _op69 == 49:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 != _b79)
                        _pc0 += 1
                    elif _op69 == 50:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 < _b79)
                        _pc0 += 1
                    elif _op69 == 52:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 <= _b79)
                        _pc0 += 1
                    elif _op69 == 53:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 >= _b79)
                        _pc0 += 1
                    elif _op69 == 54:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 is _b79)
                        _pc0 += 1
                    elif _op69 == 55:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 is not _b79)
                        _pc0 += 1
                    elif _op69 == 56:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19 in _b79)
                        _pc0 += 1
                    elif _op69 == 64:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                    elif _op69 == 65:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                    elif _op69 == 66:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                    elif _op69 == 80:
                        _tmp15 = _c0[_pc0 + 1]
                        if _tmp15:
                            _val60 = _stk0[-_tmp15:]
                            del _stk0[-_tmp15:]
                        else:
                            _val60 = []
                        _stk0.append(_stk0.pop()(*_val60))
                        _pc0 += 2
                    elif _op69 == 81:
                        _stk0.append(getattr(_stk0.pop(), _names49[_c0[_pc0 + 1]]))
                        _pc0 += 2
                    elif _op69 == 82:
                        _val60 = _stk0.pop()
                        setattr(_stk0.pop(), _names49[_c0[_pc0 + 1]], _val60)
                        _pc0 += 2
                    elif _op69 == 83:
                        _tmp15 = _c0[_pc0 + 2]
                        _val60 = [_stk0.pop() for _ in range(_tmp15)][::-1]
                        _stk0.append(getattr(_stk0.pop(), _names49[_c0[_pc0 + 1]])(*_val60))
                        _pc0 += 3
                    elif _op69 == 84:
                        _tmp15 = _c0[_pc0 + 1]
                        if _tmp15:
                            _val60 = _stk0[-_tmp15:]
                            del _stk0[-_tmp15:]
                        else:
                            _val60 = []
                        _stk0.append(_val60)
                        _pc0 += 2
                    elif _op69 == 85:
                        _tmp15 = _c0[_pc0 + 1]
                        if _tmp15:
                            _val60 = tuple(_stk0[-_tmp15:])
                            del _stk0[-_tmp15:]
                        else:
                            _val60 = ()
                        _stk0.append(_val60)
                        _pc0 += 2
                    elif _op69 == 86:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(_a19[_b79])
                        _pc0 += 1
                    elif _op69 == 87:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _val60 = _stk0.pop()
                        _a19[_b79] = _val60
                        _pc0 += 1
                    elif _op69 == 88:
                        _val60 = list(_stk0.pop())
                        if len(_val60) != _c0[_pc0 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk0.extend(reversed(_val60))
                        _pc0 += 2
                    elif _op69 == 89:
                        _tmp15 = _c0[_pc0 + 1]
                        _val60 = {}
                        _q161 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp15)]
                        for _q229, _q330 in reversed(_q161):
                            _val60[_q330] = _q229
                        _stk0.append(_val60)
                        _pc0 += 2
                    elif _op69 == 90:
                        _b79 = _stk0.pop()
                        _a19 = _stk0.pop()
                        _stk0.append(slice(_a19, _b79))
                        _pc0 += 1
                    elif _op69 == 96:
                        _stk0.append(iter(_stk0.pop()))
                        _pc0 += 1
                    elif _op69 == 97:
                        _val60 = next(_stk0[-1], _sent45)
                        if _val60 is _sent45:
                            _stk0.pop()
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        else:
                            _stk0.append(_val60)
                            _pc0 += 3
                    elif _op69 == 112:
                        return _stk0.pop()
                    elif _op69 == 120:
                        _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                        _pc0 += 3
                    elif _op69 == 121:
                        _eh0.pop()
                        _pc0 += 1
                    elif _op69 == 122:
                        _tmp15 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        _c0[_tmp15] ^= _c0[_pc0 + 3] ^ _mb0
                        _pc0 += 4
                    elif _op69 == 123:
                        raise _stk0.pop()
                    elif _op69 == 128:
                        _tmp15 = _loc91[_c0[_pc0 + 2]]
                        if _tmp15 is _unb94:
                            raise UnboundLocalError('cannot access local variable')
                        _regs0[_c0[_pc0 + 1]] = _tmp15
                        _pc0 += 3
                    elif _op69 == 129:
                        _loc91[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                        _pc0 += 3
                    elif _op69 == 130:
                        _stk0.append(_regs0[_c0[_pc0 + 1]])
                        _pc0 += 2
                    elif _op69 == 131:
                        _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op69 == 132:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op69 == 134:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op69 == 144:
                        _shared13[_c0[_pc0 + 1]].append(_stk0.pop())
                        _pc0 += 2
                    elif _op69 == 145:
                        _stk0.append(_shared13[_c0[_pc0 + 1]].pop())
                        _pc0 += 2
                    elif _op69 == 148:
                        _pc0 += 1
                        break
                    elif _op69 == 160:
                        _stk0.append(_stk0[-1])
                        _loc91[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op69 == 161:
                        _loc91[_c0[_pc0 + 2]] = _consts23[_c0[_pc0 + 1]]
                        _pc0 += 3
                    elif _op69 == 254:
                        _pc0 += 1
                    elif _op69 == 255:
                        return _stk0[-1] if _stk0 else None
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        elif _seg_vm22 == 1:
            _ic1 = 0
            while _pc1 < len(_c1):
                try:
                    _ic1 += 1
                    _op69 = _ot1[_c1[_pc1] & 255]
                    if _op69 in _dh1:
                        _pc1 = _dh1[_op69](_stk1, _loc91, _consts23, _names49, _gl40, _c1, _pc1, _regs1, _shared13, _bi96, _unb94)
                        continue
                    if _op69 == 1:
                        _stk1.append(_consts23[_c1[_pc1 + 1]])
                        _pc1 += 2
                    elif _op69 == 2:
                        _tmp15 = _loc91[_c1[_pc1 + 1]]
                        if _tmp15 is _unb94:
                            raise UnboundLocalError('cannot access local variable')
                        _stk1.append(_tmp15)
                        _pc1 += 2
                    elif _op69 == 3:
                        _loc91[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op69 == 4:
                        _tmp15 = _names49[_c1[_pc1 + 1]]
                        if _tmp15 in _gl40:
                            _stk1.append(_gl40[_tmp15])
                        elif _tmp15 in _bi96:
                            _stk1.append(_bi96[_tmp15])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp15)
                        _pc1 += 2
                    elif _op69 == 5:
                        _gl40[_names49[_c1[_pc1 + 1]]] = _stk1.pop()
                        _pc1 += 2
                    elif _op69 == 6:
                        _stk1.append(_stk1[-1])
                        _pc1 += 1
                    elif _op69 == 8:
                        _stk1[-1], _stk1[-2] = (_stk1[-2], _stk1[-1])
                        _pc1 += 1
                    elif _op69 == 16:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 + _b79)
                        _pc1 += 1
                    elif _op69 == 17:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 - _b79)
                        _pc1 += 1
                    elif _op69 == 18:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 * _b79)
                        _pc1 += 1
                    elif _op69 == 19:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 % _b79)
                        _pc1 += 1
                    elif _op69 == 20:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 // _b79)
                        _pc1 += 1
                    elif _op69 == 21:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 ** _b79)
                        _pc1 += 1
                    elif _op69 == 23:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 & _b79)
                        _pc1 += 1
                    elif _op69 == 24:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 | _b79)
                        _pc1 += 1
                    elif _op69 == 25:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 << _b79)
                        _pc1 += 1
                    elif _op69 == 26:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 >> _b79)
                        _pc1 += 1
                    elif _op69 == 32:
                        _stk1.append(-_stk1.pop())
                        _pc1 += 1
                    elif _op69 == 33:
                        _stk1.append(~_stk1.pop())
                        _pc1 += 1
                    elif _op69 == 34:
                        _stk1.append(not _stk1.pop())
                        _pc1 += 1
                    elif _op69 == 48:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 == _b79)
                        _pc1 += 1
                    elif _op69 == 49:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 != _b79)
                        _pc1 += 1
                    elif _op69 == 51:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 > _b79)
                        _pc1 += 1
                    elif _op69 == 52:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 <= _b79)
                        _pc1 += 1
                    elif _op69 == 53:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 >= _b79)
                        _pc1 += 1
                    elif _op69 == 54:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 is _b79)
                        _pc1 += 1
                    elif _op69 == 55:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 is not _b79)
                        _pc1 += 1
                    elif _op69 == 56:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19 in _b79)
                        _pc1 += 1
                    elif _op69 == 64:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                    elif _op69 == 65:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if _stk1.pop() else _pc1 + 3
                    elif _op69 == 66:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if not _stk1.pop() else _pc1 + 3
                    elif _op69 == 80:
                        _tmp15 = _c1[_pc1 + 1]
                        if _tmp15:
                            _val60 = _stk1[-_tmp15:]
                            del _stk1[-_tmp15:]
                        else:
                            _val60 = []
                        _stk1.append(_stk1.pop()(*_val60))
                        _pc1 += 2
                    elif _op69 == 81:
                        _stk1.append(getattr(_stk1.pop(), _names49[_c1[_pc1 + 1]]))
                        _pc1 += 2
                    elif _op69 == 82:
                        _val60 = _stk1.pop()
                        setattr(_stk1.pop(), _names49[_c1[_pc1 + 1]], _val60)
                        _pc1 += 2
                    elif _op69 == 83:
                        _tmp15 = _c1[_pc1 + 2]
                        _val60 = [_stk1.pop() for _ in range(_tmp15)][::-1]
                        _stk1.append(getattr(_stk1.pop(), _names49[_c1[_pc1 + 1]])(*_val60))
                        _pc1 += 3
                    elif _op69 == 84:
                        _tmp15 = _c1[_pc1 + 1]
                        if _tmp15:
                            _val60 = _stk1[-_tmp15:]
                            del _stk1[-_tmp15:]
                        else:
                            _val60 = []
                        _stk1.append(_val60)
                        _pc1 += 2
                    elif _op69 == 85:
                        _tmp15 = _c1[_pc1 + 1]
                        if _tmp15:
                            _val60 = tuple(_stk1[-_tmp15:])
                            del _stk1[-_tmp15:]
                        else:
                            _val60 = ()
                        _stk1.append(_val60)
                        _pc1 += 2
                    elif _op69 == 86:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(_a19[_b79])
                        _pc1 += 1
                    elif _op69 == 87:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _val60 = _stk1.pop()
                        _a19[_b79] = _val60
                        _pc1 += 1
                    elif _op69 == 88:
                        _val60 = list(_stk1.pop())
                        if len(_val60) != _c1[_pc1 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk1.extend(reversed(_val60))
                        _pc1 += 2
                    elif _op69 == 89:
                        _tmp15 = _c1[_pc1 + 1]
                        _val60 = {}
                        _q161 = [(_stk1.pop(), _stk1.pop()) for _ in range(_tmp15)]
                        for _q229, _q330 in reversed(_q161):
                            _val60[_q330] = _q229
                        _stk1.append(_val60)
                        _pc1 += 2
                    elif _op69 == 90:
                        _b79 = _stk1.pop()
                        _a19 = _stk1.pop()
                        _stk1.append(slice(_a19, _b79))
                        _pc1 += 1
                    elif _op69 == 96:
                        _stk1.append(iter(_stk1.pop()))
                        _pc1 += 1
                    elif _op69 == 97:
                        _val60 = next(_stk1[-1], _sent45)
                        if _val60 is _sent45:
                            _stk1.pop()
                            _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                        else:
                            _stk1.append(_val60)
                            _pc1 += 3
                    elif _op69 == 112:
                        return _stk1.pop()
                    elif _op69 == 120:
                        _eh1.append(_c1[_pc1 + 1] | _c1[_pc1 + 2] << 8)
                        _pc1 += 3
                    elif _op69 == 121:
                        _eh1.pop()
                        _pc1 += 1
                    elif _op69 == 122:
                        _tmp15 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                        _c1[_tmp15] ^= _c1[_pc1 + 3] ^ _mb1
                        _pc1 += 4
                    elif _op69 == 123:
                        raise _stk1.pop()
                    elif _op69 == 128:
                        _tmp15 = _loc91[_c1[_pc1 + 2]]
                        if _tmp15 is _unb94:
                            raise UnboundLocalError('cannot access local variable')
                        _regs1[_c1[_pc1 + 1]] = _tmp15
                        _pc1 += 3
                    elif _op69 == 129:
                        _loc91[_c1[_pc1 + 2]] = _regs1[_c1[_pc1 + 1]]
                        _pc1 += 3
                    elif _op69 == 130:
                        _stk1.append(_regs1[_c1[_pc1 + 1]])
                        _pc1 += 2
                    elif _op69 == 131:
                        _regs1[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op69 == 132:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op69 == 133:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] + _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op69 == 134:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] - _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op69 == 144:
                        _shared13[_c1[_pc1 + 1]].append(_stk1.pop())
                        _pc1 += 2
                    elif _op69 == 145:
                        _stk1.append(_shared13[_c1[_pc1 + 1]].pop())
                        _pc1 += 2
                    elif _op69 == 148:
                        _pc1 += 1
                        break
                    elif _op69 == 160:
                        _stk1.append(_stk1[-1])
                        _loc91[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op69 == 161:
                        _loc91[_c1[_pc1 + 2]] = _consts23[_c1[_pc1 + 1]]
                        _pc1 += 3
                    elif _op69 == 255:
                        return _stk1[-1] if _stk1 else None
                except Exception as _exc:
                    if _eh1:
                        _pc1 = _eh1.pop()
                        _stk1.append(_exc)
                    else:
                        raise
        elif _seg_vm22 == 2:
            _ic2 = 0
            while _pc2 < len(_c2):
                try:
                    _ic2 += 1
                    _op69 = _ot2[_c2[_pc2] & 255]
                    if _op69 in _dh2:
                        _pc2 = _dh2[_op69](_stk2, _loc91, _consts23, _names49, _gl40, _c2, _pc2, _regs2, _shared13, _bi96, _unb94)
                        continue
                    if _op69 == 1:
                        _stk2.append(_consts23[_c2[_pc2 + 1]])
                        _pc2 += 2
                    elif _op69 == 2:
                        _tmp15 = _loc91[_c2[_pc2 + 1]]
                        if _tmp15 is _unb94:
                            raise UnboundLocalError('cannot access local variable')
                        _stk2.append(_tmp15)
                        _pc2 += 2
                    elif _op69 == 3:
                        _loc91[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op69 == 4:
                        _tmp15 = _names49[_c2[_pc2 + 1]]
                        if _tmp15 in _gl40:
                            _stk2.append(_gl40[_tmp15])
                        elif _tmp15 in _bi96:
                            _stk2.append(_bi96[_tmp15])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp15)
                        _pc2 += 2
                    elif _op69 == 6:
                        _stk2.append(_stk2[-1])
                        _pc2 += 1
                    elif _op69 == 7:
                        _stk2.pop()
                        _pc2 += 1
                    elif _op69 == 8:
                        _stk2[-1], _stk2[-2] = (_stk2[-2], _stk2[-1])
                        _pc2 += 1
                    elif _op69 == 16:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 + _b79)
                        _pc2 += 1
                    elif _op69 == 17:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 - _b79)
                        _pc2 += 1
                    elif _op69 == 18:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 * _b79)
                        _pc2 += 1
                    elif _op69 == 19:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 % _b79)
                        _pc2 += 1
                    elif _op69 == 20:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 // _b79)
                        _pc2 += 1
                    elif _op69 == 21:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 ** _b79)
                        _pc2 += 1
                    elif _op69 == 22:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 ^ _b79)
                        _pc2 += 1
                    elif _op69 == 23:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 & _b79)
                        _pc2 += 1
                    elif _op69 == 24:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 | _b79)
                        _pc2 += 1
                    elif _op69 == 25:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 << _b79)
                        _pc2 += 1
                    elif _op69 == 26:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 >> _b79)
                        _pc2 += 1
                    elif _op69 == 33:
                        _stk2.append(~_stk2.pop())
                        _pc2 += 1
                    elif _op69 == 34:
                        _stk2.append(not _stk2.pop())
                        _pc2 += 1
                    elif _op69 == 48:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 == _b79)
                        _pc2 += 1
                    elif _op69 == 50:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 < _b79)
                        _pc2 += 1
                    elif _op69 == 51:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 > _b79)
                        _pc2 += 1
                    elif _op69 == 52:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 <= _b79)
                        _pc2 += 1
                    elif _op69 == 53:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 >= _b79)
                        _pc2 += 1
                    elif _op69 == 54:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 is _b79)
                        _pc2 += 1
                    elif _op69 == 55:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 is not _b79)
                        _pc2 += 1
                    elif _op69 == 56:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19 in _b79)
                        _pc2 += 1
                    elif _op69 == 64:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                    elif _op69 == 65:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if _stk2.pop() else _pc2 + 3
                    elif _op69 == 66:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if not _stk2.pop() else _pc2 + 3
                    elif _op69 == 80:
                        _tmp15 = _c2[_pc2 + 1]
                        if _tmp15:
                            _val60 = _stk2[-_tmp15:]
                            del _stk2[-_tmp15:]
                        else:
                            _val60 = []
                        _stk2.append(_stk2.pop()(*_val60))
                        _pc2 += 2
                    elif _op69 == 81:
                        _stk2.append(getattr(_stk2.pop(), _names49[_c2[_pc2 + 1]]))
                        _pc2 += 2
                    elif _op69 == 82:
                        _val60 = _stk2.pop()
                        setattr(_stk2.pop(), _names49[_c2[_pc2 + 1]], _val60)
                        _pc2 += 2
                    elif _op69 == 83:
                        _tmp15 = _c2[_pc2 + 2]
                        _val60 = [_stk2.pop() for _ in range(_tmp15)][::-1]
                        _stk2.append(getattr(_stk2.pop(), _names49[_c2[_pc2 + 1]])(*_val60))
                        _pc2 += 3
                    elif _op69 == 84:
                        _tmp15 = _c2[_pc2 + 1]
                        if _tmp15:
                            _val60 = _stk2[-_tmp15:]
                            del _stk2[-_tmp15:]
                        else:
                            _val60 = []
                        _stk2.append(_val60)
                        _pc2 += 2
                    elif _op69 == 85:
                        _tmp15 = _c2[_pc2 + 1]
                        if _tmp15:
                            _val60 = tuple(_stk2[-_tmp15:])
                            del _stk2[-_tmp15:]
                        else:
                            _val60 = ()
                        _stk2.append(_val60)
                        _pc2 += 2
                    elif _op69 == 86:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(_a19[_b79])
                        _pc2 += 1
                    elif _op69 == 87:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _val60 = _stk2.pop()
                        _a19[_b79] = _val60
                        _pc2 += 1
                    elif _op69 == 88:
                        _val60 = list(_stk2.pop())
                        if len(_val60) != _c2[_pc2 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk2.extend(reversed(_val60))
                        _pc2 += 2
                    elif _op69 == 89:
                        _tmp15 = _c2[_pc2 + 1]
                        _val60 = {}
                        _q161 = [(_stk2.pop(), _stk2.pop()) for _ in range(_tmp15)]
                        for _q229, _q330 in reversed(_q161):
                            _val60[_q330] = _q229
                        _stk2.append(_val60)
                        _pc2 += 2
                    elif _op69 == 90:
                        _b79 = _stk2.pop()
                        _a19 = _stk2.pop()
                        _stk2.append(slice(_a19, _b79))
                        _pc2 += 1
                    elif _op69 == 96:
                        _stk2.append(iter(_stk2.pop()))
                        _pc2 += 1
                    elif _op69 == 97:
                        _val60 = next(_stk2[-1], _sent45)
                        if _val60 is _sent45:
                            _stk2.pop()
                            _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                        else:
                            _stk2.append(_val60)
                            _pc2 += 3
                    elif _op69 == 112:
                        return _stk2.pop()
                    elif _op69 == 120:
                        _eh2.append(_c2[_pc2 + 1] | _c2[_pc2 + 2] << 8)
                        _pc2 += 3
                    elif _op69 == 121:
                        _eh2.pop()
                        _pc2 += 1
                    elif _op69 == 122:
                        _tmp15 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                        _c2[_tmp15] ^= _c2[_pc2 + 3] ^ _mb2
                        _pc2 += 4
                    elif _op69 == 123:
                        raise _stk2.pop()
                    elif _op69 == 128:
                        _tmp15 = _loc91[_c2[_pc2 + 2]]
                        if _tmp15 is _unb94:
                            raise UnboundLocalError('cannot access local variable')
                        _regs2[_c2[_pc2 + 1]] = _tmp15
                        _pc2 += 3
                    elif _op69 == 129:
                        _loc91[_c2[_pc2 + 2]] = _regs2[_c2[_pc2 + 1]]
                        _pc2 += 3
                    elif _op69 == 130:
                        _stk2.append(_regs2[_c2[_pc2 + 1]])
                        _pc2 += 2
                    elif _op69 == 131:
                        _regs2[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op69 == 132:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op69 == 133:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] + _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op69 == 134:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] - _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op69 == 144:
                        _shared13[_c2[_pc2 + 1]].append(_stk2.pop())
                        _pc2 += 2
                    elif _op69 == 145:
                        _stk2.append(_shared13[_c2[_pc2 + 1]].pop())
                        _pc2 += 2
                    elif _op69 == 148:
                        _pc2 += 1
                        break
                    elif _op69 == 160:
                        _stk2.append(_stk2[-1])
                        _loc91[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op69 == 161:
                        _loc91[_c2[_pc2 + 2]] = _consts23[_c2[_pc2 + 1]]
                        _pc2 += 3
                    elif _op69 == 254:
                        _pc2 += 1
                    elif _op69 == 255:
                        return _stk2[-1] if _stk2 else None
                except Exception as _exc:
                    if _eh2:
                        _pc2 = _eh2.pop()
                        _stk2.append(_exc)
                    else:
                        raise
        if len(_loc91) != 0:
            return None
        _si63 += 1
    if _si63 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def init():
    return _vm343435422()

def _xn816440412(_cs47):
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
    _r89 = (((_cs47[1] * 5 & 18446744073709551615) << 7 | (_cs47[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp36 = _cs47[1] << 17 & 18446744073709551615
    _cs47[2] ^= _cs47[0]
    _cs47[3] ^= _cs47[1]
    _cs47[1] ^= _cs47[2]
    _cs47[0] ^= _cs47[3]
    _cs47[2] ^= _tmp36
    _cs47[3] = (_cs47[3] << 45 | _cs47[3] >> 19) & 18446744073709551615
    return _r89

def _xd816440412(_v052, _v164, _k86):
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
    _delta18 = 2654435769
    _s39 = _delta18 * 32 & 4294967295
    for _ in range(32):
        _v164 = _v164 - ((_v052 << 4 ^ _v052 >> 5) + _v052 ^ _s39 + _k86[_s39 >> 11 & 3]) & 4294967295
        _s39 = _s39 - _delta18 & 4294967295
        _v052 = _v052 - ((_v164 << 4 ^ _v164 >> 5) + _v164 ^ _s39 + _k86[_s39 & 3]) & 4294967295
    return (_v052, _v164)
_ub816440412 = __b0__['object']()

def _cser816440412(_c):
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
            _add(_cser816440412(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init816440412():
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
    _ek1 = (516287544, 6098919, 1140828119, 3897598397)
    _ed1 = [0, 87, 91, 131, 235, 145, 35, 82, 13, 85, 216, 35, 225, 111, 81, 37]
    for _bi15 in range(0, len(_ed1), 8):
        _v052 = _ed1[_bi15] << 24 | _ed1[_bi15 + 1] << 16 | _ed1[_bi15 + 2] << 8 | _ed1[_bi15 + 3]
        _v164 = _ed1[_bi15 + 4] << 24 | _ed1[_bi15 + 5] << 16 | _ed1[_bi15 + 6] << 8 | _ed1[_bi15 + 7]
        _v052, _v164 = _xd816440412(_v052, _v164, _ek1)
        _c1.extend([_v052 >> 24 & 255, _v052 >> 16 & 255, _v052 >> 8 & 255, _v052 & 255, _v164 >> 24 & 255, _v164 >> 16 & 255, _v164 >> 8 & 255, _v164 & 255])
    _c0 = bytearray()
    _ek0 = (2278462366, 1352030648, 3466624021, 1755059262)
    _ed0 = [43, 42, 29, 121, 196, 159, 203, 116, 122, 173, 120, 53, 196, 163, 76, 177, 49, 210, 47, 62, 162, 211, 220, 240, 88, 3, 94, 190, 122, 133, 219, 145, 229, 171, 193, 87, 28, 125, 3, 97, 4, 237, 230, 155, 204, 93, 1, 50, 255, 245, 191, 81, 86, 147, 16, 133, 95, 255, 187, 230, 244, 110, 57, 84, 25, 20, 174, 250, 243, 101, 241, 108, 97, 198, 144, 56, 77, 254, 12, 108, 253, 252, 126, 119, 139, 93, 121, 190, 95, 24, 130, 183, 59, 89, 239, 177, 189, 175, 181, 175, 207, 122, 3, 163, 43, 194, 188, 148, 126, 126, 16, 91, 122, 95, 2, 54, 86, 205, 248, 124, 22, 112, 89, 119, 203, 192, 188, 71, 17, 8, 141, 156, 54, 122, 210, 77]
    for _bi15 in range(0, len(_ed0), 8):
        _v052 = _ed0[_bi15] << 24 | _ed0[_bi15 + 1] << 16 | _ed0[_bi15 + 2] << 8 | _ed0[_bi15 + 3]
        _v164 = _ed0[_bi15 + 4] << 24 | _ed0[_bi15 + 5] << 16 | _ed0[_bi15 + 6] << 8 | _ed0[_bi15 + 7]
        _v052, _v164 = _xd816440412(_v052, _v164, _ek0)
        _c0.extend([_v052 >> 24 & 255, _v052 >> 16 & 255, _v052 >> 8 & 255, _v052 & 255, _v164 >> 24 & 255, _v164 >> 16 & 255, _v164 >> 8 & 255, _v164 & 255])
    _c0 = _c0[:133]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 83), (7, 109), (11, 119), (15, 126)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise OSError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'\xac\xdbB\x8f\xea\xe6P\x9fPW\x84F7\x07\xabT-\xef\x10C\xa2B\xce\xebBt\x84\x92\xa1Y]\x16', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b"C\xf3\x14\xdeH\xb3_'\xaa!\x1d\xce)XA\x9d\xf0h\x19f\x94Y\x01\xaeiP\x8d\xb5\xb3\xa2\x84b"):
        raise OSError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [9862875791393711475, 6863240525386254683, 9387937813091829444, 11214721672577274614]]
    for _bi15 in range(len(_c0)):
        _c0[_bi15] ^= _xn816440412(_cs0) & 255
    _ot0 = [31, 154, 91, 85, 105, 238, 244, 76, 48, 250, 55, 8, 169, 128, 29, 192, 20, 67, 115, 92, 80, 161, 1, 46, 255, 34, 41, 134, 43, 206, 144, 216, 122, 212, 137, 147, 150, 26, 44, 88, 208, 172, 171, 10, 22, 98, 156, 83, 143, 87, 146, 27, 184, 249, 71, 168, 15, 32, 113, 219, 50, 30, 35, 86, 109, 63, 74, 148, 138, 65, 56, 89, 241, 152, 243, 42, 142, 170, 62, 100, 185, 253, 177, 213, 19, 135, 99, 110, 207, 180, 157, 222, 141, 24, 103, 9, 201, 226, 118, 94, 179, 151, 155, 93, 189, 78, 54, 36, 221, 228, 232, 75, 199, 81, 187, 210, 237, 102, 7, 18, 234, 220, 49, 215, 248, 191, 198, 202, 47, 117, 111, 97, 129, 181, 158, 136, 167, 196, 116, 205, 230, 57, 245, 6, 68, 0, 194, 112, 235, 14, 28, 175, 139, 204, 246, 251, 164, 40, 131, 145, 52, 51, 59, 90, 231, 114, 223, 240, 165, 70, 21, 173, 69, 193, 2, 58, 227, 186, 211, 200, 159, 84, 120, 106, 140, 174, 188, 182, 39, 229, 72, 203, 132, 53, 101, 176, 239, 153, 16, 183, 166, 33, 254, 124, 11, 5, 95, 64, 37, 23, 242, 25, 13, 45, 214, 126, 163, 73, 127, 12, 195, 224, 77, 218, 104, 209, 130, 197, 225, 96, 4, 38, 178, 252, 66, 60, 119, 61, 3, 17, 217, 107, 149, 162, 123, 133, 121, 79, 236, 247, 190, 82, 233, 125, 160, 108]
    _hm0 = [(16, '_hf0_0'), (22, '_hf0_1'), (84, '_hf0_2'), (4, '_hf0_3'), (25, '_hf0_4')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b"\xf5'\xd4&)D\x04h\x15\xeb6\x02f:\xdd\xbf"[j % 16] for j, b in enumerate([145, 66, 178, 6, 118, 44, 98, 88, 74, 219, 30, 113, 74, 86, 241, 220, 217, 73, 248, 65, 5, 32, 40, 24, 57, 153, 26, 106, 74, 88, 241, 202, 220, 29, 222, 6, 75, 121, 119, 70, 101, 132, 70, 42, 79, 1, 188, 130, 134, 9, 164, 73, 89, 108, 45, 83, 102, 197, 87, 114, 22, 95, 179, 219, 221, 70, 255, 68, 0, 127, 118, 13, 97, 158, 68, 108, 70, 74, 246, 142, 255, 67, 177, 64, 9, 27, 108, 14, 37, 180, 7, 42, 21, 22, 177, 147, 150, 11, 186, 10, 78, 104, 96, 68, 101, 199, 68, 46, 14, 22, 191, 147, 128, 14, 238, 44, 9, 38, 57, 27, 59, 155, 89, 114, 78, 19, 230, 222, 200, 84, 250, 86, 70, 52, 44, 65, 46, 152, 24, 99, 22, 74, 184, 209, 145, 15, 181, 120, 75, 109, 63, 26, 112, 159, 67, 112, 8, 26, 173, 148, 196, 45, 176, 67, 79, 100, 91, 0, 115, 219, 105, 48, 78, 73, 241, 211, 217, 68, 248, 72, 5, 35, 40, 12, 57, 155, 26, 112, 74, 82, 241, 221, 217, 82, 253, 28, 35, 100, 112, 85, 113, 176, 70, 41, 87, 103, 215, 159, 156, 65, 244, 82, 19, 50, 57, 27, 78, 198, 66, 56, 59, 1, 185, 218, 153, 7, 167, 125, 4, 48, 62, 53, 31, 203, 83, 110, 21, 95, 231, 201, 200, 124, 137, 44, 9, 55, 42, 9, 101, 155, 83, 108, 2, 18, 171, 150, 206, 85, 177, 82, 92, 54, 106, 72, 101, 192, 4, 8, 2, 95, 187, 159, 170, 79, 178, 22, 118, 119, 44, 27, 57, 135, 26, 97, 74, 84, 241, 216, 217, 67, 248, 86, 5, 54, 40, 0, 57, 137, 26, 119, 79, 0, 215, 159, 129, 26, 186, 125, 77, 31, 116, 67, 36, 182, 107, 8, 70, 83, 187, 159, 129, 7, 189, 72, 9, 35, 62, 27, 59, 138, 70, 114, 3, 84, 185, 151, 146, 124, 160, 123, 0, 78, 36, 13, 121, 130, 80, 34, 18, 26, 180, 209, 213, 69, 238, 85, 7, 37, 116, 24, 112, 133, 82, 42, 4, 97, 169, 226, 220, 45, 244, 67, 69, 55, 97, 82, 103, 138, 95, 113, 3, 26, 147, 222, 152, 66, 145, 84, 91, 43, 118, 64, 55, 133, 87, 111, 3, 26, 250, 154, 134, 0, 244, 79, 90, 100, 106, 7, 97, 203, 82, 103, 0, 83, 179, 218, 145, 5, 244, 3, 9, 48, 45, 98, 53, 153, 83, 118, 19, 72, 179, 159, 133, 12, 230, 44, 77, 33, 98, 72, 74, 131, 80, 50, 57, 14, 245, 204, 217, 75, 248, 69, 5, 42, 40, 15, 57, 143, 26, 114, 74, 72, 241, 215, 217, 69, 248, 83, 0, 126, 14, 72, 119, 214, 69, 44, 22, 85, 173, 151, 220, 28, 181, 27, 90, 106, 116, 7, 101, 195, 31, 57, 21, 20, 188, 207, 133, 66, 186, 66, 1, 37, 56, 84, 119, 194, 13, 112, 3, 78, 168, 205, 155, 7, 164, 13, 24, 78])))
    _consts70 = [0]
    _names48 = ['N', 'range', 'Q']
    _h = __b0__['__import__']('hmac').new(b'egX\xbb\xbd\xad\x15\xf1U\x05\x1d\x1e/*(\t]\xb0Dq\x8f{\xabd2\xe6\xd52\x89\xd0\xb5\xdc', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts70).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names48).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser816440412(_vm816440412.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'\xa3+\x91\xfa\x98sxQD?\xfa\xc1\xba\xb0Gr~I\xe0c\xb8\x10\xf6\xb5g\x96\xf0\x96[\x07\x93\x06'):
        raise OSError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {16: _ns0['_hf0_0'], 22: _ns0['_hf0_1'], 84: _ns0['_hf0_2'], 4: _ns0['_hf0_3'], 25: _ns0['_hf0_4']}
    return ([bytes(_c0)], [_ot0], [_dh0], _consts70, _names48, [_mb0])
_vcf816440412 = [None]

def _vm816440412(*_a85):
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
    _sent51 = object()
    _unb95 = _ub816440412
    if _vcf816440412[0] is None:
        _vcf816440412[0] = _init816440412()
    _cb, _ots, _dhs, _consts70, _names48, _mbs = _vcf816440412[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _shared98 = [[] for _ in range(1)]
    _loc89 = list(_a85[:2]) + [_unb95] * 4
    _gl10 = __b0__['globals']()
    _bi15 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _segs = [(0, 11)]
    _si23 = 0
    for _seg_vm54, _seg_n88 in _segs:
        if _seg_vm54 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op13 = _ot0[_c0[_pc0] & 255]
                    if _op13 in _dh0:
                        _pc0 = _dh0[_op13](_stk0, _loc89, _consts70, _names48, _gl10, _c0, _pc0, _regs0, _shared98, _bi15, _unb95)
                        continue
                    if _op13 == 1:
                        _stk0.append(_consts70[_c0[_pc0 + 1]])
                        _pc0 += 2
                    elif _op13 == 2:
                        _tmp36 = _loc89[_c0[_pc0 + 1]]
                        if _tmp36 is _unb95:
                            raise UnboundLocalError('cannot access local variable')
                        _stk0.append(_tmp36)
                        _pc0 += 2
                    elif _op13 == 3:
                        _loc89[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op13 == 5:
                        _gl10[_names48[_c0[_pc0 + 1]]] = _stk0.pop()
                        _pc0 += 2
                    elif _op13 == 6:
                        _stk0.append(_stk0[-1])
                        _pc0 += 1
                    elif _op13 == 7:
                        _stk0.pop()
                        _pc0 += 1
                    elif _op13 == 8:
                        _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                        _pc0 += 1
                    elif _op13 == 17:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 - _b78)
                        _pc0 += 1
                    elif _op13 == 18:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 * _b78)
                        _pc0 += 1
                    elif _op13 == 19:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 % _b78)
                        _pc0 += 1
                    elif _op13 == 20:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 // _b78)
                        _pc0 += 1
                    elif _op13 == 21:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 ** _b78)
                        _pc0 += 1
                    elif _op13 == 23:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 & _b78)
                        _pc0 += 1
                    elif _op13 == 24:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 | _b78)
                        _pc0 += 1
                    elif _op13 == 26:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 >> _b78)
                        _pc0 += 1
                    elif _op13 == 32:
                        _stk0.append(-_stk0.pop())
                        _pc0 += 1
                    elif _op13 == 33:
                        _stk0.append(~_stk0.pop())
                        _pc0 += 1
                    elif _op13 == 34:
                        _stk0.append(not _stk0.pop())
                        _pc0 += 1
                    elif _op13 == 48:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 == _b78)
                        _pc0 += 1
                    elif _op13 == 49:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 != _b78)
                        _pc0 += 1
                    elif _op13 == 50:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 < _b78)
                        _pc0 += 1
                    elif _op13 == 51:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 > _b78)
                        _pc0 += 1
                    elif _op13 == 52:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 <= _b78)
                        _pc0 += 1
                    elif _op13 == 53:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 >= _b78)
                        _pc0 += 1
                    elif _op13 == 54:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 is _b78)
                        _pc0 += 1
                    elif _op13 == 55:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 is not _b78)
                        _pc0 += 1
                    elif _op13 == 56:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85 in _b78)
                        _pc0 += 1
                    elif _op13 == 64:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                    elif _op13 == 65:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                    elif _op13 == 66:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                    elif _op13 == 80:
                        _tmp36 = _c0[_pc0 + 1]
                        if _tmp36:
                            _val79 = _stk0[-_tmp36:]
                            del _stk0[-_tmp36:]
                        else:
                            _val79 = []
                        _stk0.append(_stk0.pop()(*_val79))
                        _pc0 += 2
                    elif _op13 == 81:
                        _stk0.append(getattr(_stk0.pop(), _names48[_c0[_pc0 + 1]]))
                        _pc0 += 2
                    elif _op13 == 82:
                        _val79 = _stk0.pop()
                        setattr(_stk0.pop(), _names48[_c0[_pc0 + 1]], _val79)
                        _pc0 += 2
                    elif _op13 == 83:
                        _tmp36 = _c0[_pc0 + 2]
                        _val79 = [_stk0.pop() for _ in range(_tmp36)][::-1]
                        _stk0.append(getattr(_stk0.pop(), _names48[_c0[_pc0 + 1]])(*_val79))
                        _pc0 += 3
                    elif _op13 == 85:
                        _tmp36 = _c0[_pc0 + 1]
                        if _tmp36:
                            _val79 = tuple(_stk0[-_tmp36:])
                            del _stk0[-_tmp36:]
                        else:
                            _val79 = ()
                        _stk0.append(_val79)
                        _pc0 += 2
                    elif _op13 == 86:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(_a85[_b78])
                        _pc0 += 1
                    elif _op13 == 87:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _val79 = _stk0.pop()
                        _a85[_b78] = _val79
                        _pc0 += 1
                    elif _op13 == 88:
                        _val79 = list(_stk0.pop())
                        if len(_val79) != _c0[_pc0 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk0.extend(reversed(_val79))
                        _pc0 += 2
                    elif _op13 == 89:
                        _tmp36 = _c0[_pc0 + 1]
                        _val79 = {}
                        _q145 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp36)]
                        for _q287, _q399 in reversed(_q145):
                            _val79[_q399] = _q287
                        _stk0.append(_val79)
                        _pc0 += 2
                    elif _op13 == 90:
                        _b78 = _stk0.pop()
                        _a85 = _stk0.pop()
                        _stk0.append(slice(_a85, _b78))
                        _pc0 += 1
                    elif _op13 == 96:
                        _stk0.append(iter(_stk0.pop()))
                        _pc0 += 1
                    elif _op13 == 97:
                        _val79 = next(_stk0[-1], _sent51)
                        if _val79 is _sent51:
                            _stk0.pop()
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        else:
                            _stk0.append(_val79)
                            _pc0 += 3
                    elif _op13 == 112:
                        return _stk0.pop()
                    elif _op13 == 120:
                        _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                        _pc0 += 3
                    elif _op13 == 121:
                        _eh0.pop()
                        _pc0 += 1
                    elif _op13 == 122:
                        _tmp36 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        _c0[_tmp36] ^= _c0[_pc0 + 3] ^ _mb0
                        _pc0 += 4
                    elif _op13 == 123:
                        raise _stk0.pop()
                    elif _op13 == 128:
                        _tmp36 = _loc89[_c0[_pc0 + 2]]
                        if _tmp36 is _unb95:
                            raise UnboundLocalError('cannot access local variable')
                        _regs0[_c0[_pc0 + 1]] = _tmp36
                        _pc0 += 3
                    elif _op13 == 129:
                        _loc89[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                        _pc0 += 3
                    elif _op13 == 130:
                        _stk0.append(_regs0[_c0[_pc0 + 1]])
                        _pc0 += 2
                    elif _op13 == 131:
                        _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op13 == 132:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op13 == 133:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op13 == 134:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op13 == 144:
                        _shared98[_c0[_pc0 + 1]].append(_stk0.pop())
                        _pc0 += 2
                    elif _op13 == 145:
                        _stk0.append(_shared98[_c0[_pc0 + 1]].pop())
                        _pc0 += 2
                    elif _op13 == 148:
                        _pc0 += 1
                        break
                    elif _op13 == 160:
                        _loc89[_c0[_pc0 + 2]] = _consts70[_c0[_pc0 + 1]]
                        _pc0 += 3
                    elif _op13 == 161:
                        _stk0.append(_stk0[-1])
                        _loc89[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op13 == 254:
                        _pc0 += 1
                    elif _op13 == 255:
                        return _stk0[-1] if _stk0 else None
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        if len(_loc89) != 6:
            return None
        _si23 += 1
    if _si23 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def poly_mul(a, b):
    return _vm816440412(a, b)

def _xn459979820(_cs17):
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
    _r63 = (((_cs17[1] * 5 & 18446744073709551615) << 7 | (_cs17[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp55 = _cs17[1] << 17 & 18446744073709551615
    _cs17[2] ^= _cs17[0]
    _cs17[3] ^= _cs17[1]
    _cs17[1] ^= _cs17[2]
    _cs17[0] ^= _cs17[3]
    _cs17[2] ^= _tmp55
    _cs17[3] = (_cs17[3] << 45 | _cs17[3] >> 19) & 18446744073709551615
    return _r63

def _xd459979820(_v042, _v113, _k76):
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
    _delta25 = 2654435769
    _s92 = _delta25 * 32 & 4294967295
    for _ in range(32):
        _v113 = _v113 - ((_v042 << 4 ^ _v042 >> 5) + _v042 ^ _s92 + _k76[_s92 >> 11 & 3]) & 4294967295
        _s92 = _s92 - _delta25 & 4294967295
        _v042 = _v042 - ((_v113 << 4 ^ _v113 >> 5) + _v113 ^ _s92 + _k76[_s92 & 3]) & 4294967295
    return (_v042, _v113)
_ub459979820 = __b0__['object']()

def _cser459979820(_c):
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
            _add(_cser459979820(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init459979820():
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
        raise RuntimeError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise RuntimeError()
    _c4 = bytearray()
    _ek4 = (1478526206, 2165790340, 3914883411, 1958474466)
    _ed4 = [4, 113, 34, 84, 196, 188, 243, 203]
    for _bi41 in range(0, len(_ed4), 8):
        _v042 = _ed4[_bi41] << 24 | _ed4[_bi41 + 1] << 16 | _ed4[_bi41 + 2] << 8 | _ed4[_bi41 + 3]
        _v113 = _ed4[_bi41 + 4] << 24 | _ed4[_bi41 + 5] << 16 | _ed4[_bi41 + 6] << 8 | _ed4[_bi41 + 7]
        _v042, _v113 = _xd459979820(_v042, _v113, _ek4)
        _c4.extend([_v042 >> 24 & 255, _v042 >> 16 & 255, _v042 >> 8 & 255, _v042 & 255, _v113 >> 24 & 255, _v113 >> 16 & 255, _v113 >> 8 & 255, _v113 & 255])
    _c4 = _c4[:1]
    _cz4 = bytearray(_c4)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz4)) or (_mp[1] >= len(_cz4)):
            raise RuntimeError()
        _cz4[_mp[0]] = 0
        _cz4[_mp[1]] = 0
    _iv4 = __b0__['__import__']('hmac').new(b'\xa8\xe1\x04\xf2Izie\xb9\xeb\xe99\xc4\xd1\x9f\x11\xf6c\xfc\xf5\xfcpM\xff\x8d[@\xa6\xdd\x88{\x91', bytes([4]) + bytes(_cz4), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv4, b'e<\xc9\xc0\xa7{\xe0\xa4\x07\xa8\x80\x1d0\x92b\xdc\x16\n\x0fM\x17?[\xfd\xb2\\\x8f\x17\xbf#\xa8\xf1'):
        raise RuntimeError()
    _mb4 = _iv4[0] % 255 + 1
    _cs4 = [w ^ int.from_bytes(_iv4[:8], 'little') for w in [4777822290364899052, 11617780303645453269, 5968381525350484051, 359089803630617541]]
    for _bi41 in range(len(_c4)):
        _c4[_bi41] ^= _xn459979820(_cs4) & 255
    _c0 = bytearray()
    _ek0 = (103562029, 916505027, 3870910606, 81090520)
    _ed0 = [108, 173, 102, 248, 97, 117, 231, 57, 188, 30, 161, 177, 56, 245, 190, 71, 4, 206, 144, 163, 41, 163, 140, 254, 185, 88, 244, 198, 146, 245, 71, 155, 142, 221, 233, 13, 158, 186, 7, 171]
    for _bi41 in range(0, len(_ed0), 8):
        _v042 = _ed0[_bi41] << 24 | _ed0[_bi41 + 1] << 16 | _ed0[_bi41 + 2] << 8 | _ed0[_bi41 + 3]
        _v113 = _ed0[_bi41 + 4] << 24 | _ed0[_bi41 + 5] << 16 | _ed0[_bi41 + 6] << 8 | _ed0[_bi41 + 7]
        _v042, _v113 = _xd459979820(_v042, _v113, _ek0)
        _c0.extend([_v042 >> 24 & 255, _v042 >> 16 & 255, _v042 >> 8 & 255, _v042 & 255, _v113 >> 24 & 255, _v113 >> 16 & 255, _v113 >> 8 & 255, _v113 & 255])
    _c0 = _c0[:33]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 23), (7, 31)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise RuntimeError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'\xa8\xe1\x04\xf2Izie\xb9\xeb\xe99\xc4\xd1\x9f\x11\xf6c\xfc\xf5\xfcpM\xff\x8d[@\xa6\xdd\x88{\x91', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'\xa4\xad\xd6\x19Z\xc55\x0c\x06\xd6\x9d\xd8\x86\xc4\xd1\x96\xa2\xf1pl\xb0\xe8*)\xae\xd4\x83\x1d\x0e\x8b\xea\x88'):
        raise RuntimeError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [12317092581957897130, 9290191407667057097, 184746062602360191, 5203317256285868157]]
    for _bi41 in range(len(_c0)):
        _c0[_bi41] ^= _xn459979820(_cs0) & 255
    _c1 = bytearray()
    _ek1 = (1903605627, 2502516353, 2294538401, 203491106)
    _ed1 = [27, 46, 222, 6, 68, 18, 19, 254]
    for _bi41 in range(0, len(_ed1), 8):
        _v042 = _ed1[_bi41] << 24 | _ed1[_bi41 + 1] << 16 | _ed1[_bi41 + 2] << 8 | _ed1[_bi41 + 3]
        _v113 = _ed1[_bi41 + 4] << 24 | _ed1[_bi41 + 5] << 16 | _ed1[_bi41 + 6] << 8 | _ed1[_bi41 + 7]
        _v042, _v113 = _xd459979820(_v042, _v113, _ek1)
        _c1.extend([_v042 >> 24 & 255, _v042 >> 16 & 255, _v042 >> 8 & 255, _v042 & 255, _v113 >> 24 & 255, _v113 >> 16 & 255, _v113 >> 8 & 255, _v113 & 255])
    _c1 = _c1[:1]
    _cz1 = bytearray(_c1)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz1)) or (_mp[1] >= len(_cz1)):
            raise RuntimeError()
        _cz1[_mp[0]] = 0
        _cz1[_mp[1]] = 0
    _iv1 = __b0__['__import__']('hmac').new(b'\xa8\xe1\x04\xf2Izie\xb9\xeb\xe99\xc4\xd1\x9f\x11\xf6c\xfc\xf5\xfcpM\xff\x8d[@\xa6\xdd\x88{\x91', bytes([1]) + bytes(_cz1), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv1, b'+\x80\x1f\xf0:\x8f\xaf\xa6\xc8\xce\\\x02]7\x00\x15\x02[\xb5@\xb4\x1c\xb2\xbe\xeb\x9c\xcay6\x8e\x07E'):
        raise RuntimeError()
    _mb1 = _iv1[0] % 255 + 1
    _cs1 = [w ^ int.from_bytes(_iv1[:8], 'little') for w in [15702229490526023681, 18089055760201407121, 1104990976146001149, 2054113363687541726]]
    for _bi41 in range(len(_c1)):
        _c1[_bi41] ^= _xn459979820(_cs1) & 255
    _c2 = bytearray()
    _ek2 = (1585870832, 1406487533, 782323957, 2051370495)
    _ed2 = [71, 115, 72, 82, 167, 228, 249, 44]
    for _bi41 in range(0, len(_ed2), 8):
        _v042 = _ed2[_bi41] << 24 | _ed2[_bi41 + 1] << 16 | _ed2[_bi41 + 2] << 8 | _ed2[_bi41 + 3]
        _v113 = _ed2[_bi41 + 4] << 24 | _ed2[_bi41 + 5] << 16 | _ed2[_bi41 + 6] << 8 | _ed2[_bi41 + 7]
        _v042, _v113 = _xd459979820(_v042, _v113, _ek2)
        _c2.extend([_v042 >> 24 & 255, _v042 >> 16 & 255, _v042 >> 8 & 255, _v042 & 255, _v113 >> 24 & 255, _v113 >> 16 & 255, _v113 >> 8 & 255, _v113 & 255])
    _c2 = _c2[:1]
    _cz2 = bytearray(_c2)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz2)) or (_mp[1] >= len(_cz2)):
            raise RuntimeError()
        _cz2[_mp[0]] = 0
        _cz2[_mp[1]] = 0
    _iv2 = __b0__['__import__']('hmac').new(b'\xa8\xe1\x04\xf2Izie\xb9\xeb\xe99\xc4\xd1\x9f\x11\xf6c\xfc\xf5\xfcpM\xff\x8d[@\xa6\xdd\x88{\x91', bytes([2]) + bytes(_cz2), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv2, b't\x90[\x08\x9b\xc83\x15[\xaf\xf91\x13\xdc\xe4\xa4\xb2\xa2V\x9f\x81T\xef\xd0"\xd0|\x85-\x13`\xfe'):
        raise RuntimeError()
    _mb2 = _iv2[0] % 255 + 1
    _cs2 = [w ^ int.from_bytes(_iv2[:8], 'little') for w in [18446459144332625355, 12585455600667044879, 5092291850860692245, 15606492620979774777]]
    for _bi41 in range(len(_c2)):
        _c2[_bi41] ^= _xn459979820(_cs2) & 255
    _c3 = bytearray()
    _ek3 = (4253808927, 2591239571, 2549091561, 1359929013)
    _ed3 = [129, 129, 126, 177, 118, 127, 42, 224]
    for _bi41 in range(0, len(_ed3), 8):
        _v042 = _ed3[_bi41] << 24 | _ed3[_bi41 + 1] << 16 | _ed3[_bi41 + 2] << 8 | _ed3[_bi41 + 3]
        _v113 = _ed3[_bi41 + 4] << 24 | _ed3[_bi41 + 5] << 16 | _ed3[_bi41 + 6] << 8 | _ed3[_bi41 + 7]
        _v042, _v113 = _xd459979820(_v042, _v113, _ek3)
        _c3.extend([_v042 >> 24 & 255, _v042 >> 16 & 255, _v042 >> 8 & 255, _v042 & 255, _v113 >> 24 & 255, _v113 >> 16 & 255, _v113 >> 8 & 255, _v113 & 255])
    _c3 = _c3[:1]
    _cz3 = bytearray(_c3)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz3)) or (_mp[1] >= len(_cz3)):
            raise RuntimeError()
        _cz3[_mp[0]] = 0
        _cz3[_mp[1]] = 0
    _iv3 = __b0__['__import__']('hmac').new(b'\xa8\xe1\x04\xf2Izie\xb9\xeb\xe99\xc4\xd1\x9f\x11\xf6c\xfc\xf5\xfcpM\xff\x8d[@\xa6\xdd\x88{\x91', bytes([3]) + bytes(_cz3), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv3, b't\xd8`&\x1f\x03\xc8\xfa\x94rb\x9e\xd0\xc4\xe8wp\xd7\x12M\x88t%\xac\xc9$\xb9B9(\xc4t'):
        raise RuntimeError()
    _mb3 = _iv3[0] % 255 + 1
    _cs3 = [w ^ int.from_bytes(_iv3[:8], 'little') for w in [6197751320069929822, 14118659266746249759, 13352003340466469883, 3387682453399816734]]
    for _bi41 in range(len(_c3)):
        _c3[_bi41] ^= _xn459979820(_cs3) & 255
    _c5 = bytearray()
    _ek5 = (4180721485, 2604663890, 2678153034, 505156473)
    _ed5 = [134, 7, 99, 144, 181, 127, 144, 12, 28, 158, 55, 41, 143, 107, 56, 217]
    for _bi41 in range(0, len(_ed5), 8):
        _v042 = _ed5[_bi41] << 24 | _ed5[_bi41 + 1] << 16 | _ed5[_bi41 + 2] << 8 | _ed5[_bi41 + 3]
        _v113 = _ed5[_bi41 + 4] << 24 | _ed5[_bi41 + 5] << 16 | _ed5[_bi41 + 6] << 8 | _ed5[_bi41 + 7]
        _v042, _v113 = _xd459979820(_v042, _v113, _ek5)
        _c5.extend([_v042 >> 24 & 255, _v042 >> 16 & 255, _v042 >> 8 & 255, _v042 & 255, _v113 >> 24 & 255, _v113 >> 16 & 255, _v113 >> 8 & 255, _v113 & 255])
    _ot0 = [180, 239, 41, 158, 169, 99, 200, 9, 59, 40, 191, 229, 115, 189, 245, 154, 23, 172, 33, 29, 34, 231, 207, 110, 3, 170, 214, 177, 30, 196, 145, 147, 73, 173, 241, 151, 132, 91, 55, 78, 24, 93, 230, 163, 6, 90, 222, 15, 255, 37, 39, 97, 66, 225, 119, 129, 223, 74, 186, 161, 128, 109, 26, 103, 56, 210, 102, 220, 114, 150, 168, 4, 192, 0, 118, 136, 141, 156, 254, 142, 98, 237, 164, 31, 155, 19, 43, 199, 17, 13, 135, 175, 236, 81, 153, 8, 194, 133, 148, 27, 171, 44, 120, 16, 68, 57, 28, 174, 228, 76, 20, 253, 84, 124, 176, 12, 152, 107, 54, 22, 134, 1, 36, 82, 80, 221, 138, 244, 165, 104, 226, 187, 143, 178, 213, 50, 2, 224, 108, 202, 209, 61, 130, 204, 240, 77, 203, 111, 25, 65, 208, 250, 246, 95, 123, 167, 18, 106, 126, 69, 116, 235, 185, 47, 85, 112, 182, 139, 218, 198, 42, 79, 211, 63, 188, 100, 113, 87, 88, 232, 206, 51, 35, 60, 64, 179, 21, 183, 101, 71, 193, 212, 105, 10, 11, 157, 146, 242, 216, 67, 121, 96, 252, 46, 219, 122, 58, 45, 83, 131, 94, 248, 238, 234, 125, 201, 49, 72, 233, 86, 243, 195, 70, 137, 181, 32, 217, 159, 251, 52, 144, 5, 140, 149, 160, 215, 227, 205, 14, 190, 62, 127, 166, 38, 184, 89, 53, 249, 117, 162, 48, 197, 247, 92, 75, 7]
    _hm0 = [(32, '_hf0_0'), (1, '_hf0_1'), (26, '_hf0_2')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'u\\K\x8dSM2\xb0Z5\x968i\x9c\xbb\x9b'[j % 16] for j, b in enumerate([17, 57, 45, 173, 12, 37, 84, 128, 5, 5, 190, 75, 69, 240, 151, 248, 89, 50, 103, 234, 127, 41, 30, 192, 118, 71, 186, 80, 69, 254, 151, 238, 92, 102, 65, 173, 32, 99, 83, 192, 42, 80, 248, 92, 65, 177, 200, 181, 5, 51, 59, 165, 122, 100, 9, 194, 63, 65, 227, 74, 7, 188, 203, 176, 68, 86, 47, 232, 53, 109, 109, 216, 60, 5, 201, 9, 65, 239, 151, 247, 89, 63, 103, 227, 127, 42, 30, 212, 118, 69, 186, 74, 69, 244, 151, 249, 89, 41, 98, 183, 89, 109, 65, 158, 59, 69, 230, 93, 7, 248, 147, 248, 46, 56, 16, 253, 120, 124, 111, 237, 115, 14, 228, 93, 29, 233, 201, 245, 85, 44, 96, 191, 89, 41, 87, 214, 122, 106, 254, 94, 89, 195, 137, 179, 6, 112, 39, 161, 48, 97, 92, 156, 61, 25, 242, 20, 25, 176, 201, 183, 29, 112, 41, 161, 38, 100, 8, 186, 122, 87, 171, 75, 71, 236, 212, 235, 93, 117, 112, 236, 110, 62, 28, 192, 53, 69, 190, 17, 82, 239, 149, 250, 5, 44, 46, 227, 55, 101, 83, 142, 100, 87, 191, 3, 27, 249, 207, 238, 7, 50, 107, 253, 120, 124, 56])))
    _ot1 = [142, 36, 64, 108, 175, 45, 18, 187, 12, 70, 124, 96, 68, 87, 41, 55, 20, 247, 26, 63, 77, 129, 42, 154, 169, 47, 176, 120, 134, 67, 206, 99, 218, 197, 203, 94, 48, 6, 17, 105, 254, 59, 210, 139, 53, 104, 58, 109, 39, 167, 30, 174, 141, 98, 33, 122, 85, 38, 171, 202, 211, 153, 143, 249, 191, 140, 15, 144, 82, 213, 225, 227, 95, 160, 136, 238, 183, 101, 198, 184, 117, 65, 157, 221, 186, 212, 130, 220, 242, 49, 9, 164, 232, 4, 73, 44, 66, 190, 69, 209, 62, 8, 152, 128, 37, 214, 217, 199, 193, 80, 89, 200, 51, 230, 240, 28, 231, 147, 92, 16, 88, 163, 32, 201, 192, 149, 158, 233, 172, 81, 52, 155, 107, 97, 79, 40, 78, 35, 179, 250, 137, 159, 50, 57, 84, 112, 46, 219, 185, 5, 86, 178, 196, 100, 150, 114, 116, 182, 72, 118, 216, 194, 237, 223, 21, 75, 181, 207, 60, 115, 27, 126, 245, 125, 146, 248, 251, 133, 204, 13, 161, 121, 11, 71, 123, 156, 29, 111, 165, 31, 91, 226, 119, 103, 132, 246, 222, 145, 102, 14, 7, 151, 215, 177, 166, 243, 2, 239, 83, 43, 10, 168, 113, 208, 34, 127, 61, 234, 189, 180, 0, 22, 148, 228, 224, 56, 170, 173, 244, 138, 205, 54, 93, 252, 253, 135, 255, 236, 3, 162, 195, 106, 110, 235, 19, 24, 25, 241, 74, 188, 1, 131, 76, 229, 90, 23]
    _hm1 = []
    _hs1 = b''
    _ot2 = [175, 141, 232, 205, 189, 235, 246, 26, 181, 109, 251, 197, 127, 73, 105, 190, 156, 101, 115, 17, 34, 49, 255, 12, 254, 245, 15, 165, 228, 146, 96, 172, 58, 202, 60, 199, 135, 40, 179, 118, 107, 62, 159, 88, 152, 178, 226, 18, 150, 230, 173, 133, 187, 20, 31, 111, 7, 25, 166, 27, 200, 69, 67, 137, 130, 240, 155, 10, 209, 37, 28, 220, 16, 102, 0, 61, 131, 52, 170, 29, 193, 53, 160, 68, 225, 1, 77, 217, 35, 139, 148, 54, 239, 216, 91, 113, 103, 164, 128, 98, 177, 203, 87, 162, 38, 120, 92, 198, 252, 192, 236, 182, 195, 56, 3, 24, 185, 151, 70, 114, 243, 132, 215, 167, 238, 74, 22, 80, 201, 93, 144, 85, 106, 64, 154, 39, 84, 48, 145, 11, 47, 119, 81, 218, 21, 211, 140, 161, 183, 163, 30, 97, 244, 110, 79, 157, 100, 224, 13, 123, 14, 169, 186, 242, 104, 5, 143, 233, 134, 210, 23, 78, 188, 6, 43, 57, 65, 72, 82, 83, 208, 33, 212, 42, 196, 117, 158, 46, 204, 227, 222, 136, 214, 221, 171, 2, 184, 138, 149, 9, 122, 229, 116, 94, 168, 41, 112, 153, 207, 174, 231, 45, 191, 180, 76, 90, 36, 59, 142, 176, 253, 99, 75, 66, 248, 126, 250, 206, 19, 129, 247, 234, 63, 8, 86, 51, 32, 249, 44, 147, 55, 95, 237, 125, 241, 108, 4, 223, 89, 50, 219, 213, 121, 124, 71, 194]
    _hm2 = []
    _hs2 = b''
    _ot3 = [41, 167, 109, 250, 77, 216, 9, 248, 169, 50, 173, 244, 62, 54, 178, 66, 200, 83, 241, 218, 23, 76, 123, 136, 3, 47, 233, 202, 110, 60, 87, 18, 96, 85, 176, 114, 168, 247, 118, 67, 180, 30, 152, 230, 17, 252, 8, 21, 190, 113, 90, 145, 75, 254, 104, 195, 45, 94, 148, 158, 103, 201, 22, 240, 70, 150, 25, 189, 213, 16, 1, 182, 127, 165, 221, 160, 111, 125, 37, 253, 24, 99, 220, 102, 205, 68, 43, 217, 48, 35, 107, 144, 225, 80, 143, 46, 179, 197, 135, 64, 32, 196, 235, 159, 185, 52, 15, 133, 214, 227, 82, 58, 222, 239, 193, 71, 121, 129, 242, 53, 208, 163, 55, 181, 192, 172, 100, 191, 105, 155, 79, 251, 117, 36, 49, 128, 74, 246, 51, 120, 6, 89, 188, 29, 177, 149, 170, 92, 199, 5, 57, 255, 147, 219, 69, 78, 33, 232, 132, 234, 209, 61, 142, 198, 86, 88, 0, 27, 207, 4, 81, 183, 73, 20, 171, 229, 112, 31, 40, 139, 162, 119, 212, 231, 65, 95, 154, 224, 211, 131, 126, 161, 138, 93, 186, 84, 174, 166, 98, 215, 210, 187, 206, 245, 249, 7, 115, 12, 56, 204, 164, 184, 236, 124, 140, 223, 42, 39, 44, 106, 59, 97, 153, 130, 72, 134, 108, 26, 10, 228, 141, 116, 34, 91, 28, 13, 226, 151, 63, 137, 19, 238, 175, 11, 194, 2, 157, 156, 243, 237, 38, 101, 146, 122, 203, 14]
    _hm3 = []
    _hs3 = b''
    _ot4 = [211, 72, 226, 10, 199, 59, 115, 25, 0, 121, 138, 185, 131, 114, 181, 27, 207, 57, 129, 101, 60, 86, 141, 140, 35, 173, 201, 122, 144, 119, 248, 130, 103, 164, 123, 96, 143, 63, 99, 183, 78, 219, 61, 38, 240, 174, 229, 8, 212, 146, 169, 197, 178, 90, 108, 95, 167, 77, 205, 242, 56, 126, 193, 182, 11, 160, 159, 9, 157, 91, 134, 46, 255, 151, 47, 162, 26, 105, 228, 225, 198, 254, 153, 209, 234, 186, 189, 233, 21, 188, 136, 222, 214, 109, 166, 125, 13, 68, 76, 118, 149, 51, 231, 147, 113, 232, 2, 18, 54, 41, 163, 32, 81, 139, 88, 246, 135, 210, 111, 48, 155, 223, 170, 39, 30, 252, 132, 43, 100, 70, 14, 67, 216, 85, 238, 50, 24, 172, 250, 200, 227, 58, 12, 107, 154, 15, 7, 79, 165, 36, 80, 243, 49, 204, 245, 133, 106, 55, 190, 192, 82, 142, 179, 29, 23, 176, 64, 161, 206, 92, 44, 215, 208, 148, 152, 124, 218, 120, 195, 89, 66, 84, 249, 65, 158, 4, 224, 253, 128, 42, 6, 40, 116, 69, 156, 235, 177, 87, 127, 117, 97, 241, 31, 203, 194, 16, 180, 74, 1, 20, 236, 196, 37, 137, 251, 3, 73, 217, 247, 93, 28, 168, 22, 52, 19, 110, 145, 171, 244, 62, 75, 230, 187, 104, 112, 191, 221, 237, 184, 102, 45, 17, 94, 83, 202, 175, 150, 98, 71, 239, 213, 5, 220, 33, 34, 53]
    _hm4 = []
    _hs4 = b''
    _consts54 = [0, 7, 2]
    _names52 = ['P', 'Q']
    _h = __b0__['__import__']('hmac').new(b"\xf8\xf7\xee\x15\x0f\xed\xd5\xa7O\xa9\xb9q\xf3D<\x84+<\xb9k#\xc4%R\xd6t'\x83#\xb3\xec\x19", b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _h.update(len(_iv3).to_bytes(4, 'little'))
    _h.update(_iv3)
    _h.update(len(_c3).to_bytes(4, 'little'))
    _h.update(bytes(_c3))
    _h.update(len(_ot3).to_bytes(4, 'little'))
    _h.update(bytes(_ot3))
    _h.update(len(_hs3).to_bytes(4, 'little'))
    _h.update(_hs3)
    _hmr3 = __b0__['repr'](_hm3).encode()
    _h.update(len(_hmr3).to_bytes(4, 'little'))
    _h.update(_hmr3)
    _h.update(bytes([_mb3]))
    _h.update(len(_iv4).to_bytes(4, 'little'))
    _h.update(_iv4)
    _h.update(len(_c4).to_bytes(4, 'little'))
    _h.update(bytes(_c4))
    _h.update(len(_ot4).to_bytes(4, 'little'))
    _h.update(bytes(_ot4))
    _h.update(len(_hs4).to_bytes(4, 'little'))
    _h.update(_hs4)
    _hmr4 = __b0__['repr'](_hm4).encode()
    _h.update(len(_hmr4).to_bytes(4, 'little'))
    _h.update(_hmr4)
    _h.update(bytes([_mb4]))
    _tr = __b0__['repr'](_consts54).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names52).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser459979820(_vm459979820.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'\xd9\xe4t\x19\xd8\xee\xce\xa8\x9f\x88\x1c7\x1d%:O\x82Y\x9f\x9cF$a\x8b(\x00\x9d\xb1Jc1\xb2'):
        raise RuntimeError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {32: _ns0['_hf0_0'], 1: _ns0['_hf0_1'], 26: _ns0['_hf0_2']}
    _dh1 = {}
    _dh2 = {}
    _dh3 = {}
    _dh4 = {}
    return ([bytes(_c0), bytes(_c1), bytes(_c2), bytes(_c3), bytes(_c4)], [_ot0, _ot1, _ot2, _ot3, _ot4], [_dh0, _dh1, _dh2, _dh3, _dh4], _consts54, _names52, [_mb0, _mb1, _mb2, _mb3, _mb4])
_vcf459979820 = [None]

def _vm459979820(*_a54):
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
        raise RuntimeError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise RuntimeError()
    _sent56 = object()
    _unb84 = _ub459979820
    if _vcf459979820[0] is None:
        _vcf459979820[0] = _init459979820()
    _cb, _ots, _dhs, _consts54, _names52, _mbs = _vcf459979820[0]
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
    _c3 = bytearray(_cb[3])
    _ot3 = _ots[3]
    _dh3 = _dhs[3]
    _mb3 = _mbs[3]
    _c4 = bytearray(_cb[4])
    _ot4 = _ots[4]
    _dh4 = _dhs[4]
    _mb4 = _mbs[4]
    _shared97 = [[] for _ in range(4)]
    _loc79 = list(_a54[:1]) + [_unb84] * 0
    _gl55 = __b0__['globals']()
    _bi41 = __b0__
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
    _stk3 = []
    _pc3 = 0
    _regs3 = [None] * 8
    _eh3 = []
    _stk4 = []
    _pc4 = 0
    _regs4 = [None] * 8
    _eh4 = []
    _segs = [(0, 1)]
    _si85 = 0
    for _seg_vm33, _seg_n48 in _segs:
        if _seg_vm33 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op59 = _ot0[_c0[_pc0] & 255]
                    if _op59 in _dh0:
                        _pc0 = _dh0[_op59](_stk0, _loc79, _consts54, _names52, _gl55, _c0, _pc0, _regs0, _shared97, _bi41, _unb84)
                        continue
                    if _op59 < 80:
                        if _op59 < 24:
                            if _op59 < 16:
                                if _op59 < 5:
                                    if _op59 < 3:
                                        if _op59 == 2:
                                            _tmp55 = _loc79[_c0[_pc0 + 1]]
                                            if _tmp55 is _unb84:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk0.append(_tmp55)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op59 < 4:
                                        if _op59 == 3:
                                            _loc79[_c0[_pc0 + 1]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op59 == 4:
                                        _tmp55 = _names52[_c0[_pc0 + 1]]
                                        if _tmp55 in _gl55:
                                            _stk0.append(_gl55[_tmp55])
                                        elif _tmp55 in _bi41:
                                            _stk0.append(_bi41[_tmp55])
                                        else:
                                            raise NameError("name '%s' is not defined" % _tmp55)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op59 < 7:
                                    if _op59 < 6:
                                        if _op59 == 5:
                                            _gl55[_names52[_c0[_pc0 + 1]]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op59 == 6:
                                        _stk0.append(_stk0[-1])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op59 < 8:
                                    if _op59 == 7:
                                        _stk0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op59 == 8:
                                    _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 < 20:
                                if _op59 < 18:
                                    if _op59 < 17:
                                        if _op59 == 16:
                                            _b28 = _stk0.pop()
                                            _a54 = _stk0.pop()
                                            _stk0.append(_a54 + _b28)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op59 == 17:
                                        _b28 = _stk0.pop()
                                        _a54 = _stk0.pop()
                                        _stk0.append(_a54 - _b28)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op59 < 19:
                                    if _op59 == 18:
                                        _b28 = _stk0.pop()
                                        _a54 = _stk0.pop()
                                        _stk0.append(_a54 * _b28)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op59 == 19:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(_a54 % _b28)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 < 22:
                                if _op59 < 21:
                                    if _op59 == 20:
                                        _b28 = _stk0.pop()
                                        _a54 = _stk0.pop()
                                        _stk0.append(_a54 // _b28)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op59 == 21:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(_a54 ** _b28)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 < 23:
                                if _op59 == 22:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(_a54 ^ _b28)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 == 23:
                                _b28 = _stk0.pop()
                                _a54 = _stk0.pop()
                                _stk0.append(_a54 & _b28)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op59 < 52:
                            if _op59 < 48:
                                if _op59 < 33:
                                    if _op59 < 25:
                                        if _op59 == 24:
                                            _b28 = _stk0.pop()
                                            _a54 = _stk0.pop()
                                            _stk0.append(_a54 | _b28)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op59 == 25:
                                        _b28 = _stk0.pop()
                                        _a54 = _stk0.pop()
                                        _stk0.append(_a54 << _b28)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op59 < 34:
                                    if _op59 == 33:
                                        _stk0.append(~_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op59 == 34:
                                    _stk0.append(not _stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 < 50:
                                if _op59 < 49:
                                    if _op59 == 48:
                                        _b28 = _stk0.pop()
                                        _a54 = _stk0.pop()
                                        _stk0.append(_a54 == _b28)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op59 == 49:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(_a54 != _b28)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 < 51:
                                if _op59 == 50:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(_a54 < _b28)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 == 51:
                                _b28 = _stk0.pop()
                                _a54 = _stk0.pop()
                                _stk0.append(_a54 > _b28)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op59 < 56:
                            if _op59 < 54:
                                if _op59 < 53:
                                    if _op59 == 52:
                                        _b28 = _stk0.pop()
                                        _a54 = _stk0.pop()
                                        _stk0.append(_a54 <= _b28)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op59 == 53:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(_a54 >= _b28)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 < 55:
                                if _op59 == 54:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(_a54 is _b28)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 == 55:
                                _b28 = _stk0.pop()
                                _a54 = _stk0.pop()
                                _stk0.append(_a54 is not _b28)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op59 < 65:
                            if _op59 < 64:
                                if _op59 == 56:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(_a54 in _b28)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 == 64:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                            else:
                                _pc0 += 1
                        elif _op59 < 66:
                            if _op59 == 65:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                            else:
                                _pc0 += 1
                        elif _op59 == 66:
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                        else:
                            _pc0 += 1
                    elif _op59 < 122:
                        if _op59 < 88:
                            if _op59 < 84:
                                if _op59 < 82:
                                    if _op59 < 81:
                                        if _op59 == 80:
                                            _tmp55 = _c0[_pc0 + 1]
                                            if _tmp55:
                                                _val45 = _stk0[-_tmp55:]
                                                del _stk0[-_tmp55:]
                                            else:
                                                _val45 = []
                                            _stk0.append(_stk0.pop()(*_val45))
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op59 == 81:
                                        _stk0.append(getattr(_stk0.pop(), _names52[_c0[_pc0 + 1]]))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op59 < 83:
                                    if _op59 == 82:
                                        _val45 = _stk0.pop()
                                        setattr(_stk0.pop(), _names52[_c0[_pc0 + 1]], _val45)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op59 == 83:
                                    _tmp55 = _c0[_pc0 + 2]
                                    _val45 = [_stk0.pop() for _ in range(_tmp55)][::-1]
                                    _stk0.append(getattr(_stk0.pop(), _names52[_c0[_pc0 + 1]])(*_val45))
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op59 < 86:
                                if _op59 < 85:
                                    if _op59 == 84:
                                        _tmp55 = _c0[_pc0 + 1]
                                        if _tmp55:
                                            _val45 = _stk0[-_tmp55:]
                                            del _stk0[-_tmp55:]
                                        else:
                                            _val45 = []
                                        _stk0.append(_val45)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op59 == 85:
                                    _tmp55 = _c0[_pc0 + 1]
                                    if _tmp55:
                                        _val45 = tuple(_stk0[-_tmp55:])
                                        del _stk0[-_tmp55:]
                                    else:
                                        _val45 = ()
                                    _stk0.append(_val45)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op59 < 87:
                                if _op59 == 86:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(_a54[_b28])
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 == 87:
                                _b28 = _stk0.pop()
                                _a54 = _stk0.pop()
                                _val45 = _stk0.pop()
                                _a54[_b28] = _val45
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op59 < 97:
                            if _op59 < 90:
                                if _op59 < 89:
                                    if _op59 == 88:
                                        _val45 = list(_stk0.pop())
                                        if len(_val45) != _c0[_pc0 + 1]:
                                            raise ValueError('unpack mismatch')
                                        _stk0.extend(reversed(_val45))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op59 == 89:
                                    _tmp55 = _c0[_pc0 + 1]
                                    _val45 = {}
                                    _q143 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp55)]
                                    for _q242, _q385 in reversed(_q143):
                                        _val45[_q385] = _q242
                                    _stk0.append(_val45)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op59 < 96:
                                if _op59 == 90:
                                    _b28 = _stk0.pop()
                                    _a54 = _stk0.pop()
                                    _stk0.append(slice(_a54, _b28))
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op59 == 96:
                                _stk0.append(iter(_stk0.pop()))
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op59 < 120:
                            if _op59 < 112:
                                if _op59 == 97:
                                    _val45 = next(_stk0[-1], _sent56)
                                    if _val45 is _sent56:
                                        _stk0.pop()
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                    else:
                                        _stk0.append(_val45)
                                        _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op59 == 112:
                                return _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op59 < 121:
                            if _op59 == 120:
                                _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op59 == 121:
                            _eh0.pop()
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op59 < 134:
                        if _op59 < 130:
                            if _op59 < 128:
                                if _op59 < 123:
                                    if _op59 == 122:
                                        _tmp55 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                        _c0[_tmp55] ^= _c0[_pc0 + 3] ^ _mb0
                                        _pc0 += 4
                                    else:
                                        _pc0 += 1
                                elif _op59 == 123:
                                    raise _stk0.pop()
                                else:
                                    _pc0 += 1
                            elif _op59 < 129:
                                if _op59 == 128:
                                    _tmp55 = _loc79[_c0[_pc0 + 2]]
                                    if _tmp55 is _unb84:
                                        raise UnboundLocalError('cannot access local variable')
                                    _regs0[_c0[_pc0 + 1]] = _tmp55
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op59 == 129:
                                _loc79[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op59 < 132:
                            if _op59 < 131:
                                if _op59 == 130:
                                    _stk0.append(_regs0[_c0[_pc0 + 1]])
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op59 == 131:
                                _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op59 < 133:
                            if _op59 == 132:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op59 == 133:
                            _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op59 < 160:
                        if _op59 < 145:
                            if _op59 < 144:
                                if _op59 == 134:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op59 == 144:
                                _shared97[_c0[_pc0 + 1]].append(_stk0.pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op59 < 148:
                            if _op59 == 145:
                                _stk0.append(_shared97[_c0[_pc0 + 1]].pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op59 == 148:
                            _pc0 += 1
                            break
                        else:
                            _pc0 += 1
                    elif _op59 < 254:
                        if _op59 < 161:
                            if _op59 == 160:
                                _loc79[_c0[_pc0 + 2]] = _consts54[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op59 == 161:
                            _stk0.append(_stk0[-1])
                            _loc79[_c0[_pc0 + 1]] = _stk0.pop()
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op59 < 255:
                        if _op59 == 254:
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op59 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        elif _seg_vm33 == 1:
            _ic1 = 0
            while _pc1 < len(_c1):
                try:
                    _ic1 += 1
                    _op59 = _ot1[_c1[_pc1] & 255]
                    if _op59 == 1:
                        _stk1.append(_consts54[_c1[_pc1 + 1]])
                        _pc1 += 2
                    elif _op59 == 2:
                        _tmp55 = _loc79[_c1[_pc1 + 1]]
                        if _tmp55 is _unb84:
                            raise UnboundLocalError('cannot access local variable')
                        _stk1.append(_tmp55)
                        _pc1 += 2
                    elif _op59 == 3:
                        _loc79[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op59 == 4:
                        _tmp55 = _names52[_c1[_pc1 + 1]]
                        if _tmp55 in _gl55:
                            _stk1.append(_gl55[_tmp55])
                        elif _tmp55 in _bi41:
                            _stk1.append(_bi41[_tmp55])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp55)
                        _pc1 += 2
                    elif _op59 == 5:
                        _gl55[_names52[_c1[_pc1 + 1]]] = _stk1.pop()
                        _pc1 += 2
                    elif _op59 == 6:
                        _stk1.append(_stk1[-1])
                        _pc1 += 1
                    elif _op59 == 7:
                        _stk1.pop()
                        _pc1 += 1
                    elif _op59 == 8:
                        _stk1[-1], _stk1[-2] = (_stk1[-2], _stk1[-1])
                        _pc1 += 1
                    elif _op59 == 16:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 + _b28)
                        _pc1 += 1
                    elif _op59 == 17:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 - _b28)
                        _pc1 += 1
                    elif _op59 == 18:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 * _b28)
                        _pc1 += 1
                    elif _op59 == 19:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 % _b28)
                        _pc1 += 1
                    elif _op59 == 20:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 // _b28)
                        _pc1 += 1
                    elif _op59 == 21:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 ** _b28)
                        _pc1 += 1
                    elif _op59 == 22:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 ^ _b28)
                        _pc1 += 1
                    elif _op59 == 23:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 & _b28)
                        _pc1 += 1
                    elif _op59 == 24:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 | _b28)
                        _pc1 += 1
                    elif _op59 == 25:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 << _b28)
                        _pc1 += 1
                    elif _op59 == 26:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 >> _b28)
                        _pc1 += 1
                    elif _op59 == 32:
                        _stk1.append(-_stk1.pop())
                        _pc1 += 1
                    elif _op59 == 33:
                        _stk1.append(~_stk1.pop())
                        _pc1 += 1
                    elif _op59 == 34:
                        _stk1.append(not _stk1.pop())
                        _pc1 += 1
                    elif _op59 == 48:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 == _b28)
                        _pc1 += 1
                    elif _op59 == 49:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 != _b28)
                        _pc1 += 1
                    elif _op59 == 50:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 < _b28)
                        _pc1 += 1
                    elif _op59 == 51:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 > _b28)
                        _pc1 += 1
                    elif _op59 == 52:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 <= _b28)
                        _pc1 += 1
                    elif _op59 == 53:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 >= _b28)
                        _pc1 += 1
                    elif _op59 == 54:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 is _b28)
                        _pc1 += 1
                    elif _op59 == 55:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 is not _b28)
                        _pc1 += 1
                    elif _op59 == 56:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54 in _b28)
                        _pc1 += 1
                    elif _op59 == 64:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                    elif _op59 == 65:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if _stk1.pop() else _pc1 + 3
                    elif _op59 == 66:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if not _stk1.pop() else _pc1 + 3
                    elif _op59 == 80:
                        _tmp55 = _c1[_pc1 + 1]
                        if _tmp55:
                            _val45 = _stk1[-_tmp55:]
                            del _stk1[-_tmp55:]
                        else:
                            _val45 = []
                        _stk1.append(_stk1.pop()(*_val45))
                        _pc1 += 2
                    elif _op59 == 81:
                        _stk1.append(getattr(_stk1.pop(), _names52[_c1[_pc1 + 1]]))
                        _pc1 += 2
                    elif _op59 == 82:
                        _val45 = _stk1.pop()
                        setattr(_stk1.pop(), _names52[_c1[_pc1 + 1]], _val45)
                        _pc1 += 2
                    elif _op59 == 83:
                        _tmp55 = _c1[_pc1 + 2]
                        _val45 = [_stk1.pop() for _ in range(_tmp55)][::-1]
                        _stk1.append(getattr(_stk1.pop(), _names52[_c1[_pc1 + 1]])(*_val45))
                        _pc1 += 3
                    elif _op59 == 84:
                        _tmp55 = _c1[_pc1 + 1]
                        if _tmp55:
                            _val45 = _stk1[-_tmp55:]
                            del _stk1[-_tmp55:]
                        else:
                            _val45 = []
                        _stk1.append(_val45)
                        _pc1 += 2
                    elif _op59 == 85:
                        _tmp55 = _c1[_pc1 + 1]
                        if _tmp55:
                            _val45 = tuple(_stk1[-_tmp55:])
                            del _stk1[-_tmp55:]
                        else:
                            _val45 = ()
                        _stk1.append(_val45)
                        _pc1 += 2
                    elif _op59 == 86:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(_a54[_b28])
                        _pc1 += 1
                    elif _op59 == 87:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _val45 = _stk1.pop()
                        _a54[_b28] = _val45
                        _pc1 += 1
                    elif _op59 == 88:
                        _val45 = list(_stk1.pop())
                        if len(_val45) != _c1[_pc1 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk1.extend(reversed(_val45))
                        _pc1 += 2
                    elif _op59 == 89:
                        _tmp55 = _c1[_pc1 + 1]
                        _val45 = {}
                        _q143 = [(_stk1.pop(), _stk1.pop()) for _ in range(_tmp55)]
                        for _q242, _q385 in reversed(_q143):
                            _val45[_q385] = _q242
                        _stk1.append(_val45)
                        _pc1 += 2
                    elif _op59 == 90:
                        _b28 = _stk1.pop()
                        _a54 = _stk1.pop()
                        _stk1.append(slice(_a54, _b28))
                        _pc1 += 1
                    elif _op59 == 96:
                        _stk1.append(iter(_stk1.pop()))
                        _pc1 += 1
                    elif _op59 == 97:
                        _val45 = next(_stk1[-1], _sent56)
                        if _val45 is _sent56:
                            _stk1.pop()
                            _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                        else:
                            _stk1.append(_val45)
                            _pc1 += 3
                    elif _op59 == 112:
                        return _stk1.pop()
                    elif _op59 == 120:
                        _eh1.append(_c1[_pc1 + 1] | _c1[_pc1 + 2] << 8)
                        _pc1 += 3
                    elif _op59 == 121:
                        _eh1.pop()
                        _pc1 += 1
                    elif _op59 == 122:
                        _tmp55 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                        _c1[_tmp55] ^= _c1[_pc1 + 3] ^ _mb1
                        _pc1 += 4
                    elif _op59 == 123:
                        raise _stk1.pop()
                    elif _op59 == 128:
                        _tmp55 = _loc79[_c1[_pc1 + 2]]
                        if _tmp55 is _unb84:
                            raise UnboundLocalError('cannot access local variable')
                        _regs1[_c1[_pc1 + 1]] = _tmp55
                        _pc1 += 3
                    elif _op59 == 129:
                        _loc79[_c1[_pc1 + 2]] = _regs1[_c1[_pc1 + 1]]
                        _pc1 += 3
                    elif _op59 == 130:
                        _stk1.append(_regs1[_c1[_pc1 + 1]])
                        _pc1 += 2
                    elif _op59 == 131:
                        _regs1[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op59 == 132:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op59 == 133:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] + _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op59 == 134:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] - _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op59 == 144:
                        _shared97[_c1[_pc1 + 1]].append(_stk1.pop())
                        _pc1 += 2
                    elif _op59 == 145:
                        _stk1.append(_shared97[_c1[_pc1 + 1]].pop())
                        _pc1 += 2
                    elif _op59 == 148:
                        _pc1 += 1
                        break
                    elif _op59 == 160:
                        _loc79[_c1[_pc1 + 2]] = _consts54[_c1[_pc1 + 1]]
                        _pc1 += 3
                    elif _op59 == 161:
                        _stk1.append(_stk1[-1])
                        _loc79[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op59 == 254:
                        _pc1 += 1
                    elif _op59 == 255:
                        return _stk1[-1] if _stk1 else None
                except Exception as _exc:
                    if _eh1:
                        _pc1 = _eh1.pop()
                        _stk1.append(_exc)
                    else:
                        raise
        elif _seg_vm33 == 2:
            _ic2 = 0
            while _pc2 < len(_c2):
                try:
                    _ic2 += 1
                    _op59 = _ot2[_c2[_pc2] & 255]
                    if _op59 == 1:
                        _stk2.append(_consts54[_c2[_pc2 + 1]])
                        _pc2 += 2
                    elif _op59 == 2:
                        _tmp55 = _loc79[_c2[_pc2 + 1]]
                        if _tmp55 is _unb84:
                            raise UnboundLocalError('cannot access local variable')
                        _stk2.append(_tmp55)
                        _pc2 += 2
                    elif _op59 == 3:
                        _loc79[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op59 == 4:
                        _tmp55 = _names52[_c2[_pc2 + 1]]
                        if _tmp55 in _gl55:
                            _stk2.append(_gl55[_tmp55])
                        elif _tmp55 in _bi41:
                            _stk2.append(_bi41[_tmp55])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp55)
                        _pc2 += 2
                    elif _op59 == 5:
                        _gl55[_names52[_c2[_pc2 + 1]]] = _stk2.pop()
                        _pc2 += 2
                    elif _op59 == 6:
                        _stk2.append(_stk2[-1])
                        _pc2 += 1
                    elif _op59 == 7:
                        _stk2.pop()
                        _pc2 += 1
                    elif _op59 == 8:
                        _stk2[-1], _stk2[-2] = (_stk2[-2], _stk2[-1])
                        _pc2 += 1
                    elif _op59 == 16:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 + _b28)
                        _pc2 += 1
                    elif _op59 == 17:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 - _b28)
                        _pc2 += 1
                    elif _op59 == 18:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 * _b28)
                        _pc2 += 1
                    elif _op59 == 19:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 % _b28)
                        _pc2 += 1
                    elif _op59 == 20:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 // _b28)
                        _pc2 += 1
                    elif _op59 == 21:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 ** _b28)
                        _pc2 += 1
                    elif _op59 == 22:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 ^ _b28)
                        _pc2 += 1
                    elif _op59 == 23:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 & _b28)
                        _pc2 += 1
                    elif _op59 == 24:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 | _b28)
                        _pc2 += 1
                    elif _op59 == 25:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 << _b28)
                        _pc2 += 1
                    elif _op59 == 26:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 >> _b28)
                        _pc2 += 1
                    elif _op59 == 32:
                        _stk2.append(-_stk2.pop())
                        _pc2 += 1
                    elif _op59 == 33:
                        _stk2.append(~_stk2.pop())
                        _pc2 += 1
                    elif _op59 == 34:
                        _stk2.append(not _stk2.pop())
                        _pc2 += 1
                    elif _op59 == 48:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 == _b28)
                        _pc2 += 1
                    elif _op59 == 49:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 != _b28)
                        _pc2 += 1
                    elif _op59 == 50:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 < _b28)
                        _pc2 += 1
                    elif _op59 == 51:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 > _b28)
                        _pc2 += 1
                    elif _op59 == 52:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 <= _b28)
                        _pc2 += 1
                    elif _op59 == 53:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 >= _b28)
                        _pc2 += 1
                    elif _op59 == 54:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 is _b28)
                        _pc2 += 1
                    elif _op59 == 55:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 is not _b28)
                        _pc2 += 1
                    elif _op59 == 56:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54 in _b28)
                        _pc2 += 1
                    elif _op59 == 64:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                    elif _op59 == 65:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if _stk2.pop() else _pc2 + 3
                    elif _op59 == 66:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if not _stk2.pop() else _pc2 + 3
                    elif _op59 == 80:
                        _tmp55 = _c2[_pc2 + 1]
                        if _tmp55:
                            _val45 = _stk2[-_tmp55:]
                            del _stk2[-_tmp55:]
                        else:
                            _val45 = []
                        _stk2.append(_stk2.pop()(*_val45))
                        _pc2 += 2
                    elif _op59 == 81:
                        _stk2.append(getattr(_stk2.pop(), _names52[_c2[_pc2 + 1]]))
                        _pc2 += 2
                    elif _op59 == 82:
                        _val45 = _stk2.pop()
                        setattr(_stk2.pop(), _names52[_c2[_pc2 + 1]], _val45)
                        _pc2 += 2
                    elif _op59 == 83:
                        _tmp55 = _c2[_pc2 + 2]
                        _val45 = [_stk2.pop() for _ in range(_tmp55)][::-1]
                        _stk2.append(getattr(_stk2.pop(), _names52[_c2[_pc2 + 1]])(*_val45))
                        _pc2 += 3
                    elif _op59 == 84:
                        _tmp55 = _c2[_pc2 + 1]
                        if _tmp55:
                            _val45 = _stk2[-_tmp55:]
                            del _stk2[-_tmp55:]
                        else:
                            _val45 = []
                        _stk2.append(_val45)
                        _pc2 += 2
                    elif _op59 == 85:
                        _tmp55 = _c2[_pc2 + 1]
                        if _tmp55:
                            _val45 = tuple(_stk2[-_tmp55:])
                            del _stk2[-_tmp55:]
                        else:
                            _val45 = ()
                        _stk2.append(_val45)
                        _pc2 += 2
                    elif _op59 == 86:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(_a54[_b28])
                        _pc2 += 1
                    elif _op59 == 87:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _val45 = _stk2.pop()
                        _a54[_b28] = _val45
                        _pc2 += 1
                    elif _op59 == 88:
                        _val45 = list(_stk2.pop())
                        if len(_val45) != _c2[_pc2 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk2.extend(reversed(_val45))
                        _pc2 += 2
                    elif _op59 == 89:
                        _tmp55 = _c2[_pc2 + 1]
                        _val45 = {}
                        _q143 = [(_stk2.pop(), _stk2.pop()) for _ in range(_tmp55)]
                        for _q242, _q385 in reversed(_q143):
                            _val45[_q385] = _q242
                        _stk2.append(_val45)
                        _pc2 += 2
                    elif _op59 == 90:
                        _b28 = _stk2.pop()
                        _a54 = _stk2.pop()
                        _stk2.append(slice(_a54, _b28))
                        _pc2 += 1
                    elif _op59 == 96:
                        _stk2.append(iter(_stk2.pop()))
                        _pc2 += 1
                    elif _op59 == 97:
                        _val45 = next(_stk2[-1], _sent56)
                        if _val45 is _sent56:
                            _stk2.pop()
                            _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                        else:
                            _stk2.append(_val45)
                            _pc2 += 3
                    elif _op59 == 112:
                        return _stk2.pop()
                    elif _op59 == 120:
                        _eh2.append(_c2[_pc2 + 1] | _c2[_pc2 + 2] << 8)
                        _pc2 += 3
                    elif _op59 == 121:
                        _eh2.pop()
                        _pc2 += 1
                    elif _op59 == 122:
                        _tmp55 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                        _c2[_tmp55] ^= _c2[_pc2 + 3] ^ _mb2
                        _pc2 += 4
                    elif _op59 == 123:
                        raise _stk2.pop()
                    elif _op59 == 128:
                        _tmp55 = _loc79[_c2[_pc2 + 2]]
                        if _tmp55 is _unb84:
                            raise UnboundLocalError('cannot access local variable')
                        _regs2[_c2[_pc2 + 1]] = _tmp55
                        _pc2 += 3
                    elif _op59 == 129:
                        _loc79[_c2[_pc2 + 2]] = _regs2[_c2[_pc2 + 1]]
                        _pc2 += 3
                    elif _op59 == 130:
                        _stk2.append(_regs2[_c2[_pc2 + 1]])
                        _pc2 += 2
                    elif _op59 == 131:
                        _regs2[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op59 == 132:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op59 == 133:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] + _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op59 == 134:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] - _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op59 == 144:
                        _shared97[_c2[_pc2 + 1]].append(_stk2.pop())
                        _pc2 += 2
                    elif _op59 == 145:
                        _stk2.append(_shared97[_c2[_pc2 + 1]].pop())
                        _pc2 += 2
                    elif _op59 == 148:
                        _pc2 += 1
                        break
                    elif _op59 == 160:
                        _loc79[_c2[_pc2 + 2]] = _consts54[_c2[_pc2 + 1]]
                        _pc2 += 3
                    elif _op59 == 161:
                        _stk2.append(_stk2[-1])
                        _loc79[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op59 == 254:
                        _pc2 += 1
                    elif _op59 == 255:
                        return _stk2[-1] if _stk2 else None
                except Exception as _exc:
                    if _eh2:
                        _pc2 = _eh2.pop()
                        _stk2.append(_exc)
                    else:
                        raise
        elif _seg_vm33 == 3:
            _ic3 = 0
            while _pc3 < len(_c3):
                try:
                    _ic3 += 1
                    _op59 = _ot3[_c3[_pc3] & 255]
                    if _op59 < 66:
                        if _op59 < 24:
                            if _op59 < 16:
                                if _op59 < 5:
                                    if _op59 < 3:
                                        if _op59 < 2:
                                            if _op59 == 1:
                                                _stk3.append(_consts54[_c3[_pc3 + 1]])
                                                _pc3 += 2
                                            else:
                                                _pc3 += 1
                                        elif _op59 == 2:
                                            _tmp55 = _loc79[_c3[_pc3 + 1]]
                                            if _tmp55 is _unb84:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk3.append(_tmp55)
                                            _pc3 += 2
                                        else:
                                            _pc3 += 1
                                    elif _op59 < 4:
                                        if _op59 == 3:
                                            _loc79[_c3[_pc3 + 1]] = _stk3.pop()
                                            _pc3 += 2
                                        else:
                                            _pc3 += 1
                                    elif _op59 == 4:
                                        _tmp55 = _names52[_c3[_pc3 + 1]]
                                        if _tmp55 in _gl55:
                                            _stk3.append(_gl55[_tmp55])
                                        elif _tmp55 in _bi41:
                                            _stk3.append(_bi41[_tmp55])
                                        else:
                                            raise NameError("name '%s' is not defined" % _tmp55)
                                        _pc3 += 2
                                    else:
                                        _pc3 += 1
                                elif _op59 < 7:
                                    if _op59 < 6:
                                        if _op59 == 5:
                                            _gl55[_names52[_c3[_pc3 + 1]]] = _stk3.pop()
                                            _pc3 += 2
                                        else:
                                            _pc3 += 1
                                    elif _op59 == 6:
                                        _stk3.append(_stk3[-1])
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 < 8:
                                    if _op59 == 7:
                                        _stk3.pop()
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 == 8:
                                    _stk3[-1], _stk3[-2] = (_stk3[-2], _stk3[-1])
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 < 20:
                                if _op59 < 18:
                                    if _op59 < 17:
                                        if _op59 == 16:
                                            _b28 = _stk3.pop()
                                            _a54 = _stk3.pop()
                                            _stk3.append(_a54 + _b28)
                                            _pc3 += 1
                                        else:
                                            _pc3 += 1
                                    elif _op59 == 17:
                                        _b28 = _stk3.pop()
                                        _a54 = _stk3.pop()
                                        _stk3.append(_a54 - _b28)
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 < 19:
                                    if _op59 == 18:
                                        _b28 = _stk3.pop()
                                        _a54 = _stk3.pop()
                                        _stk3.append(_a54 * _b28)
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 == 19:
                                    _b28 = _stk3.pop()
                                    _a54 = _stk3.pop()
                                    _stk3.append(_a54 % _b28)
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 < 22:
                                if _op59 < 21:
                                    if _op59 == 20:
                                        _b28 = _stk3.pop()
                                        _a54 = _stk3.pop()
                                        _stk3.append(_a54 // _b28)
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 == 21:
                                    _b28 = _stk3.pop()
                                    _a54 = _stk3.pop()
                                    _stk3.append(_a54 ** _b28)
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 < 23:
                                if _op59 == 22:
                                    _b28 = _stk3.pop()
                                    _a54 = _stk3.pop()
                                    _stk3.append(_a54 ^ _b28)
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 == 23:
                                _b28 = _stk3.pop()
                                _a54 = _stk3.pop()
                                _stk3.append(_a54 & _b28)
                                _pc3 += 1
                            else:
                                _pc3 += 1
                        elif _op59 < 50:
                            if _op59 < 33:
                                if _op59 < 26:
                                    if _op59 < 25:
                                        if _op59 == 24:
                                            _b28 = _stk3.pop()
                                            _a54 = _stk3.pop()
                                            _stk3.append(_a54 | _b28)
                                            _pc3 += 1
                                        else:
                                            _pc3 += 1
                                    elif _op59 == 25:
                                        _b28 = _stk3.pop()
                                        _a54 = _stk3.pop()
                                        _stk3.append(_a54 << _b28)
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 < 32:
                                    if _op59 == 26:
                                        _b28 = _stk3.pop()
                                        _a54 = _stk3.pop()
                                        _stk3.append(_a54 >> _b28)
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 == 32:
                                    _stk3.append(-_stk3.pop())
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 < 48:
                                if _op59 < 34:
                                    if _op59 == 33:
                                        _stk3.append(~_stk3.pop())
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 == 34:
                                    _stk3.append(not _stk3.pop())
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 < 49:
                                if _op59 == 48:
                                    _b28 = _stk3.pop()
                                    _a54 = _stk3.pop()
                                    _stk3.append(_a54 == _b28)
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 == 49:
                                _b28 = _stk3.pop()
                                _a54 = _stk3.pop()
                                _stk3.append(_a54 != _b28)
                                _pc3 += 1
                            else:
                                _pc3 += 1
                        elif _op59 < 54:
                            if _op59 < 52:
                                if _op59 < 51:
                                    if _op59 == 50:
                                        _b28 = _stk3.pop()
                                        _a54 = _stk3.pop()
                                        _stk3.append(_a54 < _b28)
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 == 51:
                                    _b28 = _stk3.pop()
                                    _a54 = _stk3.pop()
                                    _stk3.append(_a54 > _b28)
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 < 53:
                                if _op59 == 52:
                                    _b28 = _stk3.pop()
                                    _a54 = _stk3.pop()
                                    _stk3.append(_a54 <= _b28)
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 == 53:
                                _b28 = _stk3.pop()
                                _a54 = _stk3.pop()
                                _stk3.append(_a54 >= _b28)
                                _pc3 += 1
                            else:
                                _pc3 += 1
                        elif _op59 < 56:
                            if _op59 < 55:
                                if _op59 == 54:
                                    _b28 = _stk3.pop()
                                    _a54 = _stk3.pop()
                                    _stk3.append(_a54 is _b28)
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 == 55:
                                _b28 = _stk3.pop()
                                _a54 = _stk3.pop()
                                _stk3.append(_a54 is not _b28)
                                _pc3 += 1
                            else:
                                _pc3 += 1
                        elif _op59 < 64:
                            if _op59 == 56:
                                _b28 = _stk3.pop()
                                _a54 = _stk3.pop()
                                _stk3.append(_a54 in _b28)
                                _pc3 += 1
                            else:
                                _pc3 += 1
                        elif _op59 < 65:
                            if _op59 == 64:
                                _pc3 = _c3[_pc3 + 1] | _c3[_pc3 + 2] << 8
                            else:
                                _pc3 += 1
                        elif _op59 == 65:
                            _pc3 = _c3[_pc3 + 1] | _c3[_pc3 + 2] << 8 if _stk3.pop() else _pc3 + 3
                        else:
                            _pc3 += 1
                    elif _op59 < 121:
                        if _op59 < 87:
                            if _op59 < 83:
                                if _op59 < 81:
                                    if _op59 < 80:
                                        if _op59 == 66:
                                            _pc3 = _c3[_pc3 + 1] | _c3[_pc3 + 2] << 8 if not _stk3.pop() else _pc3 + 3
                                        else:
                                            _pc3 += 1
                                    elif _op59 == 80:
                                        _tmp55 = _c3[_pc3 + 1]
                                        if _tmp55:
                                            _val45 = _stk3[-_tmp55:]
                                            del _stk3[-_tmp55:]
                                        else:
                                            _val45 = []
                                        _stk3.append(_stk3.pop()(*_val45))
                                        _pc3 += 2
                                    else:
                                        _pc3 += 1
                                elif _op59 < 82:
                                    if _op59 == 81:
                                        _stk3.append(getattr(_stk3.pop(), _names52[_c3[_pc3 + 1]]))
                                        _pc3 += 2
                                    else:
                                        _pc3 += 1
                                elif _op59 == 82:
                                    _val45 = _stk3.pop()
                                    setattr(_stk3.pop(), _names52[_c3[_pc3 + 1]], _val45)
                                    _pc3 += 2
                                else:
                                    _pc3 += 1
                            elif _op59 < 85:
                                if _op59 < 84:
                                    if _op59 == 83:
                                        _tmp55 = _c3[_pc3 + 2]
                                        _val45 = [_stk3.pop() for _ in range(_tmp55)][::-1]
                                        _stk3.append(getattr(_stk3.pop(), _names52[_c3[_pc3 + 1]])(*_val45))
                                        _pc3 += 3
                                    else:
                                        _pc3 += 1
                                elif _op59 == 84:
                                    _tmp55 = _c3[_pc3 + 1]
                                    if _tmp55:
                                        _val45 = _stk3[-_tmp55:]
                                        del _stk3[-_tmp55:]
                                    else:
                                        _val45 = []
                                    _stk3.append(_val45)
                                    _pc3 += 2
                                else:
                                    _pc3 += 1
                            elif _op59 < 86:
                                if _op59 == 85:
                                    _tmp55 = _c3[_pc3 + 1]
                                    if _tmp55:
                                        _val45 = tuple(_stk3[-_tmp55:])
                                        del _stk3[-_tmp55:]
                                    else:
                                        _val45 = ()
                                    _stk3.append(_val45)
                                    _pc3 += 2
                                else:
                                    _pc3 += 1
                            elif _op59 == 86:
                                _b28 = _stk3.pop()
                                _a54 = _stk3.pop()
                                _stk3.append(_a54[_b28])
                                _pc3 += 1
                            else:
                                _pc3 += 1
                        elif _op59 < 96:
                            if _op59 < 89:
                                if _op59 < 88:
                                    if _op59 == 87:
                                        _b28 = _stk3.pop()
                                        _a54 = _stk3.pop()
                                        _val45 = _stk3.pop()
                                        _a54[_b28] = _val45
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 == 88:
                                    _val45 = list(_stk3.pop())
                                    if len(_val45) != _c3[_pc3 + 1]:
                                        raise ValueError('unpack mismatch')
                                    _stk3.extend(reversed(_val45))
                                    _pc3 += 2
                                else:
                                    _pc3 += 1
                            elif _op59 < 90:
                                if _op59 == 89:
                                    _tmp55 = _c3[_pc3 + 1]
                                    _val45 = {}
                                    _q143 = [(_stk3.pop(), _stk3.pop()) for _ in range(_tmp55)]
                                    for _q242, _q385 in reversed(_q143):
                                        _val45[_q385] = _q242
                                    _stk3.append(_val45)
                                    _pc3 += 2
                                else:
                                    _pc3 += 1
                            elif _op59 == 90:
                                _b28 = _stk3.pop()
                                _a54 = _stk3.pop()
                                _stk3.append(slice(_a54, _b28))
                                _pc3 += 1
                            else:
                                _pc3 += 1
                        elif _op59 < 112:
                            if _op59 < 97:
                                if _op59 == 96:
                                    _stk3.append(iter(_stk3.pop()))
                                    _pc3 += 1
                                else:
                                    _pc3 += 1
                            elif _op59 == 97:
                                _val45 = next(_stk3[-1], _sent56)
                                if _val45 is _sent56:
                                    _stk3.pop()
                                    _pc3 = _c3[_pc3 + 1] | _c3[_pc3 + 2] << 8
                                else:
                                    _stk3.append(_val45)
                                    _pc3 += 3
                            else:
                                _pc3 += 1
                        elif _op59 < 120:
                            if _op59 == 112:
                                return _stk3.pop()
                            else:
                                _pc3 += 1
                        elif _op59 == 120:
                            _eh3.append(_c3[_pc3 + 1] | _c3[_pc3 + 2] << 8)
                            _pc3 += 3
                        else:
                            _pc3 += 1
                    elif _op59 < 133:
                        if _op59 < 129:
                            if _op59 < 123:
                                if _op59 < 122:
                                    if _op59 == 121:
                                        _eh3.pop()
                                        _pc3 += 1
                                    else:
                                        _pc3 += 1
                                elif _op59 == 122:
                                    _tmp55 = _c3[_pc3 + 1] | _c3[_pc3 + 2] << 8
                                    _c3[_tmp55] ^= _c3[_pc3 + 3] ^ _mb3
                                    _pc3 += 4
                                else:
                                    _pc3 += 1
                            elif _op59 < 128:
                                if _op59 == 123:
                                    raise _stk3.pop()
                                else:
                                    _pc3 += 1
                            elif _op59 == 128:
                                _tmp55 = _loc79[_c3[_pc3 + 2]]
                                if _tmp55 is _unb84:
                                    raise UnboundLocalError('cannot access local variable')
                                _regs3[_c3[_pc3 + 1]] = _tmp55
                                _pc3 += 3
                            else:
                                _pc3 += 1
                        elif _op59 < 131:
                            if _op59 < 130:
                                if _op59 == 129:
                                    _loc79[_c3[_pc3 + 2]] = _regs3[_c3[_pc3 + 1]]
                                    _pc3 += 3
                                else:
                                    _pc3 += 1
                            elif _op59 == 130:
                                _stk3.append(_regs3[_c3[_pc3 + 1]])
                                _pc3 += 2
                            else:
                                _pc3 += 1
                        elif _op59 < 132:
                            if _op59 == 131:
                                _regs3[_c3[_pc3 + 1]] = _stk3.pop()
                                _pc3 += 2
                            else:
                                _pc3 += 1
                        elif _op59 == 132:
                            _regs3[_c3[_pc3 + 1]] = _regs3[_c3[_pc3 + 2]]
                            _pc3 += 3
                        else:
                            _pc3 += 1
                    elif _op59 < 148:
                        if _op59 < 144:
                            if _op59 < 134:
                                if _op59 == 133:
                                    _regs3[_c3[_pc3 + 1]] = _regs3[_c3[_pc3 + 1]] + _regs3[_c3[_pc3 + 2]]
                                    _pc3 += 3
                                else:
                                    _pc3 += 1
                            elif _op59 == 134:
                                _regs3[_c3[_pc3 + 1]] = _regs3[_c3[_pc3 + 1]] - _regs3[_c3[_pc3 + 2]]
                                _pc3 += 3
                            else:
                                _pc3 += 1
                        elif _op59 < 145:
                            if _op59 == 144:
                                _shared97[_c3[_pc3 + 1]].append(_stk3.pop())
                                _pc3 += 2
                            else:
                                _pc3 += 1
                        elif _op59 == 145:
                            _stk3.append(_shared97[_c3[_pc3 + 1]].pop())
                            _pc3 += 2
                        else:
                            _pc3 += 1
                    elif _op59 < 161:
                        if _op59 < 160:
                            if _op59 == 148:
                                _pc3 += 1
                                break
                            else:
                                _pc3 += 1
                        elif _op59 == 160:
                            _loc79[_c3[_pc3 + 2]] = _consts54[_c3[_pc3 + 1]]
                            _pc3 += 3
                        else:
                            _pc3 += 1
                    elif _op59 < 254:
                        if _op59 == 161:
                            _stk3.append(_stk3[-1])
                            _loc79[_c3[_pc3 + 1]] = _stk3.pop()
                            _pc3 += 2
                        else:
                            _pc3 += 1
                    elif _op59 < 255:
                        if _op59 == 254:
                            _pc3 += 1
                        else:
                            _pc3 += 1
                    elif _op59 == 255:
                        return _stk3[-1] if _stk3 else None
                    else:
                        _pc3 += 1
                except Exception as _exc:
                    if _eh3:
                        _pc3 = _eh3.pop()
                        _stk3.append(_exc)
                    else:
                        raise
        elif _seg_vm33 == 4:
            _ic4 = 0
            while _pc4 < len(_c4):
                try:
                    _ic4 += 1
                    _op59 = _ot4[_c4[_pc4] & 255]
                    if _op59 == 1:
                        _stk4.append(_consts54[_c4[_pc4 + 1]])
                        _pc4 += 2
                    elif _op59 == 2:
                        _tmp55 = _loc79[_c4[_pc4 + 1]]
                        if _tmp55 is _unb84:
                            raise UnboundLocalError('cannot access local variable')
                        _stk4.append(_tmp55)
                        _pc4 += 2
                    elif _op59 == 3:
                        _loc79[_c4[_pc4 + 1]] = _stk4.pop()
                        _pc4 += 2
                    elif _op59 == 4:
                        _tmp55 = _names52[_c4[_pc4 + 1]]
                        if _tmp55 in _gl55:
                            _stk4.append(_gl55[_tmp55])
                        elif _tmp55 in _bi41:
                            _stk4.append(_bi41[_tmp55])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp55)
                        _pc4 += 2
                    elif _op59 == 5:
                        _gl55[_names52[_c4[_pc4 + 1]]] = _stk4.pop()
                        _pc4 += 2
                    elif _op59 == 6:
                        _stk4.append(_stk4[-1])
                        _pc4 += 1
                    elif _op59 == 7:
                        _stk4.pop()
                        _pc4 += 1
                    elif _op59 == 8:
                        _stk4[-1], _stk4[-2] = (_stk4[-2], _stk4[-1])
                        _pc4 += 1
                    elif _op59 == 16:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 + _b28)
                        _pc4 += 1
                    elif _op59 == 17:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 - _b28)
                        _pc4 += 1
                    elif _op59 == 18:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 * _b28)
                        _pc4 += 1
                    elif _op59 == 19:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 % _b28)
                        _pc4 += 1
                    elif _op59 == 20:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 // _b28)
                        _pc4 += 1
                    elif _op59 == 21:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 ** _b28)
                        _pc4 += 1
                    elif _op59 == 22:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 ^ _b28)
                        _pc4 += 1
                    elif _op59 == 23:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 & _b28)
                        _pc4 += 1
                    elif _op59 == 24:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 | _b28)
                        _pc4 += 1
                    elif _op59 == 25:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 << _b28)
                        _pc4 += 1
                    elif _op59 == 26:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 >> _b28)
                        _pc4 += 1
                    elif _op59 == 32:
                        _stk4.append(-_stk4.pop())
                        _pc4 += 1
                    elif _op59 == 33:
                        _stk4.append(~_stk4.pop())
                        _pc4 += 1
                    elif _op59 == 34:
                        _stk4.append(not _stk4.pop())
                        _pc4 += 1
                    elif _op59 == 48:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 == _b28)
                        _pc4 += 1
                    elif _op59 == 49:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 != _b28)
                        _pc4 += 1
                    elif _op59 == 50:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 < _b28)
                        _pc4 += 1
                    elif _op59 == 51:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 > _b28)
                        _pc4 += 1
                    elif _op59 == 52:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 <= _b28)
                        _pc4 += 1
                    elif _op59 == 53:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 >= _b28)
                        _pc4 += 1
                    elif _op59 == 54:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 is _b28)
                        _pc4 += 1
                    elif _op59 == 55:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 is not _b28)
                        _pc4 += 1
                    elif _op59 == 56:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54 in _b28)
                        _pc4 += 1
                    elif _op59 == 64:
                        _pc4 = _c4[_pc4 + 1] | _c4[_pc4 + 2] << 8
                    elif _op59 == 65:
                        _pc4 = _c4[_pc4 + 1] | _c4[_pc4 + 2] << 8 if _stk4.pop() else _pc4 + 3
                    elif _op59 == 66:
                        _pc4 = _c4[_pc4 + 1] | _c4[_pc4 + 2] << 8 if not _stk4.pop() else _pc4 + 3
                    elif _op59 == 80:
                        _tmp55 = _c4[_pc4 + 1]
                        if _tmp55:
                            _val45 = _stk4[-_tmp55:]
                            del _stk4[-_tmp55:]
                        else:
                            _val45 = []
                        _stk4.append(_stk4.pop()(*_val45))
                        _pc4 += 2
                    elif _op59 == 81:
                        _stk4.append(getattr(_stk4.pop(), _names52[_c4[_pc4 + 1]]))
                        _pc4 += 2
                    elif _op59 == 82:
                        _val45 = _stk4.pop()
                        setattr(_stk4.pop(), _names52[_c4[_pc4 + 1]], _val45)
                        _pc4 += 2
                    elif _op59 == 83:
                        _tmp55 = _c4[_pc4 + 2]
                        _val45 = [_stk4.pop() for _ in range(_tmp55)][::-1]
                        _stk4.append(getattr(_stk4.pop(), _names52[_c4[_pc4 + 1]])(*_val45))
                        _pc4 += 3
                    elif _op59 == 84:
                        _tmp55 = _c4[_pc4 + 1]
                        if _tmp55:
                            _val45 = _stk4[-_tmp55:]
                            del _stk4[-_tmp55:]
                        else:
                            _val45 = []
                        _stk4.append(_val45)
                        _pc4 += 2
                    elif _op59 == 85:
                        _tmp55 = _c4[_pc4 + 1]
                        if _tmp55:
                            _val45 = tuple(_stk4[-_tmp55:])
                            del _stk4[-_tmp55:]
                        else:
                            _val45 = ()
                        _stk4.append(_val45)
                        _pc4 += 2
                    elif _op59 == 86:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(_a54[_b28])
                        _pc4 += 1
                    elif _op59 == 87:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _val45 = _stk4.pop()
                        _a54[_b28] = _val45
                        _pc4 += 1
                    elif _op59 == 88:
                        _val45 = list(_stk4.pop())
                        if len(_val45) != _c4[_pc4 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk4.extend(reversed(_val45))
                        _pc4 += 2
                    elif _op59 == 89:
                        _tmp55 = _c4[_pc4 + 1]
                        _val45 = {}
                        _q143 = [(_stk4.pop(), _stk4.pop()) for _ in range(_tmp55)]
                        for _q242, _q385 in reversed(_q143):
                            _val45[_q385] = _q242
                        _stk4.append(_val45)
                        _pc4 += 2
                    elif _op59 == 90:
                        _b28 = _stk4.pop()
                        _a54 = _stk4.pop()
                        _stk4.append(slice(_a54, _b28))
                        _pc4 += 1
                    elif _op59 == 96:
                        _stk4.append(iter(_stk4.pop()))
                        _pc4 += 1
                    elif _op59 == 97:
                        _val45 = next(_stk4[-1], _sent56)
                        if _val45 is _sent56:
                            _stk4.pop()
                            _pc4 = _c4[_pc4 + 1] | _c4[_pc4 + 2] << 8
                        else:
                            _stk4.append(_val45)
                            _pc4 += 3
                    elif _op59 == 112:
                        return _stk4.pop()
                    elif _op59 == 120:
                        _eh4.append(_c4[_pc4 + 1] | _c4[_pc4 + 2] << 8)
                        _pc4 += 3
                    elif _op59 == 121:
                        _eh4.pop()
                        _pc4 += 1
                    elif _op59 == 122:
                        _tmp55 = _c4[_pc4 + 1] | _c4[_pc4 + 2] << 8
                        _c4[_tmp55] ^= _c4[_pc4 + 3] ^ _mb4
                        _pc4 += 4
                    elif _op59 == 123:
                        raise _stk4.pop()
                    elif _op59 == 128:
                        _tmp55 = _loc79[_c4[_pc4 + 2]]
                        if _tmp55 is _unb84:
                            raise UnboundLocalError('cannot access local variable')
                        _regs4[_c4[_pc4 + 1]] = _tmp55
                        _pc4 += 3
                    elif _op59 == 129:
                        _loc79[_c4[_pc4 + 2]] = _regs4[_c4[_pc4 + 1]]
                        _pc4 += 3
                    elif _op59 == 130:
                        _stk4.append(_regs4[_c4[_pc4 + 1]])
                        _pc4 += 2
                    elif _op59 == 131:
                        _regs4[_c4[_pc4 + 1]] = _stk4.pop()
                        _pc4 += 2
                    elif _op59 == 132:
                        _regs4[_c4[_pc4 + 1]] = _regs4[_c4[_pc4 + 2]]
                        _pc4 += 3
                    elif _op59 == 133:
                        _regs4[_c4[_pc4 + 1]] = _regs4[_c4[_pc4 + 1]] + _regs4[_c4[_pc4 + 2]]
                        _pc4 += 3
                    elif _op59 == 134:
                        _regs4[_c4[_pc4 + 1]] = _regs4[_c4[_pc4 + 1]] - _regs4[_c4[_pc4 + 2]]
                        _pc4 += 3
                    elif _op59 == 144:
                        _shared97[_c4[_pc4 + 1]].append(_stk4.pop())
                        _pc4 += 2
                    elif _op59 == 145:
                        _stk4.append(_shared97[_c4[_pc4 + 1]].pop())
                        _pc4 += 2
                    elif _op59 == 148:
                        _pc4 += 1
                        break
                    elif _op59 == 160:
                        _loc79[_c4[_pc4 + 2]] = _consts54[_c4[_pc4 + 1]]
                        _pc4 += 3
                    elif _op59 == 161:
                        _stk4.append(_stk4[-1])
                        _loc79[_c4[_pc4 + 1]] = _stk4.pop()
                        _pc4 += 2
                    elif _op59 == 254:
                        _pc4 += 1
                    elif _op59 == 255:
                        return _stk4[-1] if _stk4 else None
                except Exception as _exc:
                    if _eh4:
                        _pc4 = _eh4.pop()
                        _stk4.append(_exc)
                    else:
                        raise
        if len(_loc79) != 1:
            return None
        _si85 += 1
    if _si85 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def rnd(val):
    return _vm459979820(val)

def _xn281808305(_cs85):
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
    _r30 = (((_cs85[1] * 5 & 18446744073709551615) << 7 | (_cs85[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp52 = _cs85[1] << 17 & 18446744073709551615
    _cs85[2] ^= _cs85[0]
    _cs85[3] ^= _cs85[1]
    _cs85[1] ^= _cs85[2]
    _cs85[0] ^= _cs85[3]
    _cs85[2] ^= _tmp52
    _cs85[3] = (_cs85[3] << 45 | _cs85[3] >> 19) & 18446744073709551615
    return _r30

def _xd281808305(_v028, _v152, _k27):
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
    _delta79 = 2654435769
    _s63 = _delta79 * 32 & 4294967295
    for _ in range(32):
        _v152 = _v152 - ((_v028 << 4 ^ _v028 >> 5) + _v028 ^ _s63 + _k27[_s63 >> 11 & 3]) & 4294967295
        _s63 = _s63 - _delta79 & 4294967295
        _v028 = _v028 - ((_v152 << 4 ^ _v152 >> 5) + _v152 ^ _s63 + _k27[_s63 & 3]) & 4294967295
    return (_v028, _v152)
_ub281808305 = __b0__['object']()

def _cser281808305(_c):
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
            _add(_cser281808305(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init281808305():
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
    _c0 = bytearray()
    _ek0 = (956864715, 1703325016, 1435292352, 3506527593)
    _ed0 = [233, 21, 117, 87, 132, 71, 164, 111, 229, 31, 165, 80, 227, 214, 153, 167, 155, 121, 165, 126, 209, 232, 78, 214, 21, 196, 47, 13, 93, 205, 233, 61, 199, 130, 247, 78, 100, 215, 172, 60, 190, 58, 72, 136, 161, 216, 206, 39, 123, 81, 39, 178, 165, 41, 30, 60, 204, 206, 129, 217, 41, 195, 8, 221, 34, 249, 32, 20, 112, 24, 234, 205, 83, 154, 31, 240, 109, 122, 237, 67, 46, 38, 150, 78, 217, 242, 180, 177, 7, 100, 85, 69, 250, 52, 247, 230]
    for _bi61 in range(0, len(_ed0), 8):
        _v028 = _ed0[_bi61] << 24 | _ed0[_bi61 + 1] << 16 | _ed0[_bi61 + 2] << 8 | _ed0[_bi61 + 3]
        _v152 = _ed0[_bi61 + 4] << 24 | _ed0[_bi61 + 5] << 16 | _ed0[_bi61 + 6] << 8 | _ed0[_bi61 + 7]
        _v028, _v152 = _xd281808305(_v028, _v152, _ek0)
        _c0.extend([_v028 >> 24 & 255, _v028 >> 16 & 255, _v028 >> 8 & 255, _v028 & 255, _v152 >> 24 & 255, _v152 >> 16 & 255, _v152 >> 8 & 255, _v152 & 255])
    _c0 = _c0[:89]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 68), (7, 87)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise OSError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'\xbe\xde\xf7\x04Q\xb1\xc0mo;G\x13\x93\xa7\xd7\xf4\xfb\xa6\x06\tH\x83\xda\x0ccVA!\xa8\xcf\x10\x05', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'\xc3\xfb_\xd5\x86\x8a\xe1\x12\x82=\x17\xfe\x0e\xe05\x99@\xdfQdH\x19\xc0&\xc2H\xa1\xe9\xa2,\xe8\x19'):
        raise OSError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [1113152465335981491, 6568297260571907489, 15016033936971952459, 3183566691281101641]]
    for _bi61 in range(len(_c0)):
        _c0[_bi61] ^= _xn281808305(_cs0) & 255
    _c1 = bytearray()
    _ek1 = (3807661723, 1250223353, 2756461188, 2587852657)
    _ed1 = [159, 196, 154, 81, 36, 169, 161, 187, 66, 108, 144, 21, 41, 212, 237, 67]
    for _bi61 in range(0, len(_ed1), 8):
        _v028 = _ed1[_bi61] << 24 | _ed1[_bi61 + 1] << 16 | _ed1[_bi61 + 2] << 8 | _ed1[_bi61 + 3]
        _v152 = _ed1[_bi61 + 4] << 24 | _ed1[_bi61 + 5] << 16 | _ed1[_bi61 + 6] << 8 | _ed1[_bi61 + 7]
        _v028, _v152 = _xd281808305(_v028, _v152, _ek1)
        _c1.extend([_v028 >> 24 & 255, _v028 >> 16 & 255, _v028 >> 8 & 255, _v028 & 255, _v152 >> 24 & 255, _v152 >> 16 & 255, _v152 >> 8 & 255, _v152 & 255])
    _ot0 = [226, 137, 123, 138, 108, 118, 62, 242, 10, 2, 31, 243, 237, 176, 199, 50, 245, 144, 211, 49, 151, 247, 94, 178, 83, 17, 246, 28, 55, 92, 171, 76, 190, 109, 142, 212, 145, 195, 189, 105, 51, 45, 102, 15, 99, 58, 37, 35, 231, 97, 106, 200, 197, 85, 188, 155, 143, 234, 71, 90, 96, 36, 113, 29, 213, 209, 198, 250, 191, 130, 129, 218, 223, 65, 111, 13, 120, 244, 70, 114, 1, 21, 12, 7, 69, 208, 38, 154, 81, 228, 161, 131, 215, 173, 100, 25, 221, 152, 5, 27, 135, 84, 64, 78, 127, 41, 174, 252, 224, 33, 39, 75, 22, 116, 8, 169, 86, 166, 241, 156, 233, 229, 52, 34, 219, 179, 9, 139, 192, 168, 134, 56, 172, 20, 249, 141, 3, 95, 248, 220, 204, 232, 53, 236, 253, 89, 180, 162, 133, 26, 214, 117, 205, 165, 175, 121, 194, 158, 183, 23, 167, 19, 115, 4, 11, 125, 202, 6, 193, 225, 140, 68, 43, 119, 128, 217, 210, 88, 110, 184, 16, 59, 177, 164, 44, 112, 146, 87, 187, 153, 104, 82, 77, 63, 240, 163, 57, 107, 73, 150, 124, 18, 207, 40, 101, 60, 66, 201, 148, 216, 149, 251, 230, 254, 222, 103, 67, 206, 122, 42, 24, 160, 79, 30, 91, 157, 14, 185, 80, 147, 46, 47, 159, 227, 98, 72, 54, 170, 182, 93, 48, 255, 126, 74, 32, 181, 186, 132, 136, 203, 196, 61, 235, 238, 0, 239]
    _hm0 = [(85, '_hf0_0'), (6, '_hf0_1'), (2, '_hf0_2'), (1, '_hf0_3'), (133, '_hf0_4')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'\xbd\xd2\xf5\xa1/\xa0\xdc\xd6nR\xce\xe3\xd6\x06\x82\xc9'[j % 16] for j, b in enumerate([217, 183, 147, 129, 112, 200, 186, 230, 49, 98, 230, 144, 250, 106, 174, 170, 145, 188, 217, 198, 3, 196, 240, 166, 66, 32, 226, 139, 250, 100, 174, 188, 148, 232, 255, 129, 91, 157, 184, 141, 30, 121, 255, 190, 220, 38, 235, 175, 157, 166, 207, 215, 18, 212, 169, 166, 2, 55, 230, 144, 141, 43, 246, 243, 224, 251, 206, 197, 74, 204, 252, 165, 53, 127, 186, 217, 139, 12, 162, 172, 209, 161, 144, 155, 89, 157, 244, 255, 100, 114, 189, 205, 183, 118, 242, 172, 211, 182, 221, 215, 6, 155, 174, 179, 26, 39, 188, 141, 246, 118, 169, 251, 183, 182, 144, 199, 15, 255, 180, 176, 94, 13, 255, 203, 165, 42, 238, 229, 222, 254, 155, 141, 72, 140, 184, 250, 30, 126, 188, 207, 190, 42, 224, 229, 200, 251, 207, 171, 15, 211, 242, 183, 30, 34, 171, 141, 178, 46, 241, 146, 144, 227, 168, 136, 20, 210, 185, 162, 27, 32, 160, 195, 166, 45, 179, 195, 217, 183, 147, 129, 112, 200, 186, 230, 49, 96, 230, 144, 250, 106, 174, 170, 145, 188, 217, 198, 3, 196, 240, 166, 66, 32, 226, 139, 250, 100, 174, 188, 148, 232, 255, 129, 91, 157, 184, 141, 30, 121, 255, 190, 237, 112, 191, 165, 230, 166, 168, 171, 15, 201, 186, 246, 24, 114, 167, 144, 246, 115, 184, 187, 220, 187, 134, 196, 15, 245, 178, 180, 1, 39, 160, 135, 154, 105, 225, 168, 209, 151, 135, 211, 64, 210, 244, 244, 13, 51, 160, 141, 185, 114, 162, 168, 222, 177, 144, 210, 92, 128, 176, 185, 13, 51, 162, 195, 160, 103, 240, 160, 220, 176, 153, 196, 15, 135, 249, 165, 73, 112, 238, 198, 246, 114, 171, 195, 157, 161, 219, 192, 95, 208, 185, 184, 10, 122, 184, 202, 237, 116, 231, 189, 200, 160, 155, 129, 95, 139, 238, 220, 10, 55, 168, 195, 137, 110, 228, 249, 226, 225, 221, 210, 3, 204, 240, 181, 66, 60, 226, 132, 250, 98, 174, 185, 145, 160, 217, 201, 3, 194, 240, 163, 71, 104, 196, 195, 165, 40, 227, 185, 205, 183, 155, 197, 7, 195, 135, 178, 53, 34, 229, 210, 139, 91, 171, 242, 207, 183, 129, 212, 93, 206, 252, 166, 69, 96, 196, 135, 179, 96, 162, 150, 213, 180, 197, 254, 27, 136, 175, 250, 2, 126, 173, 207, 184, 42, 229, 229, 217, 254, 133, 141, 93, 140, 180, 250, 12, 126, 187, 202, 236, 12, 162, 187, 230, 182, 174, 209, 4, 145, 129, 139, 83, 32, 149, 135, 141, 118, 169, 248, 224, 143, 222, 211, 116, 196, 135, 166, 69, 96, 147, 190, 237, 116, 231, 189, 200, 160, 155, 129, 95, 139, 239, 220])))
    _consts24 = [0, 1139, 1]
    _names24 = ['poly_mul', 'rnd', 'N', 'range', 'Q']
    _h = __b0__['__import__']('hmac').new(b'\xa0\xee\xcd\xcd\x82\xf1\xc4\x90\xd2\x02b\x97d\x93-\xa9\x18V\xd7\x18J}\xf0\x1f\x9a\x8d#\xda\xd6P9p', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts24).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names24).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser281808305(_vm281808305.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'\xe2r\x87\xfa9\xa5\xf9\\\\}\xef1\xd8\xc8\x04\x13q47\xdei\xed\xccTJ\x8c\xb8X!\xfc\x97\xbe'):
        raise OSError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {85: _ns0['_hf0_0'], 6: _ns0['_hf0_1'], 2: _ns0['_hf0_2'], 1: _ns0['_hf0_3'], 133: _ns0['_hf0_4']}
    return ([bytes(_c0)], [_ot0], [_dh0], _consts24, _names24, [_mb0])
_vcf281808305 = [None]

def _vm281808305(*_a43):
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
    _sent38 = object()
    _unb65 = _ub281808305
    if _vcf281808305[0] is None:
        _vcf281808305[0] = _init281808305()
    _cb, _ots, _dhs, _consts24, _names24, _mbs = _vcf281808305[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _shared96 = [[] for _ in range(1)]
    _loc88 = list(_a43[:2]) + [_unb65] * 4
    _gl74 = __b0__['globals']()
    _bi61 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _segs = [(0, 7)]
    _si64 = 0
    for _seg_vm13, _seg_n11 in _segs:
        if _seg_vm13 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op80 = _ot0[_c0[_pc0] & 255]
                    if _op80 in _dh0:
                        _pc0 = _dh0[_op80](_stk0, _loc88, _consts24, _names24, _gl74, _c0, _pc0, _regs0, _shared96, _bi61, _unb65)
                        continue
                    if _op80 == 3:
                        _loc88[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op80 == 4:
                        _tmp52 = _names24[_c0[_pc0 + 1]]
                        if _tmp52 in _gl74:
                            _stk0.append(_gl74[_tmp52])
                        elif _tmp52 in _bi61:
                            _stk0.append(_bi61[_tmp52])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp52)
                        _pc0 += 2
                    elif _op80 == 5:
                        _gl74[_names24[_c0[_pc0 + 1]]] = _stk0.pop()
                        _pc0 += 2
                    elif _op80 == 7:
                        _stk0.pop()
                        _pc0 += 1
                    elif _op80 == 8:
                        _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                        _pc0 += 1
                    elif _op80 == 16:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 + _b90)
                        _pc0 += 1
                    elif _op80 == 17:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 - _b90)
                        _pc0 += 1
                    elif _op80 == 18:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 * _b90)
                        _pc0 += 1
                    elif _op80 == 19:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 % _b90)
                        _pc0 += 1
                    elif _op80 == 20:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 // _b90)
                        _pc0 += 1
                    elif _op80 == 21:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 ** _b90)
                        _pc0 += 1
                    elif _op80 == 22:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 ^ _b90)
                        _pc0 += 1
                    elif _op80 == 23:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 & _b90)
                        _pc0 += 1
                    elif _op80 == 24:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 | _b90)
                        _pc0 += 1
                    elif _op80 == 25:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 << _b90)
                        _pc0 += 1
                    elif _op80 == 26:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 >> _b90)
                        _pc0 += 1
                    elif _op80 == 32:
                        _stk0.append(-_stk0.pop())
                        _pc0 += 1
                    elif _op80 == 33:
                        _stk0.append(~_stk0.pop())
                        _pc0 += 1
                    elif _op80 == 34:
                        _stk0.append(not _stk0.pop())
                        _pc0 += 1
                    elif _op80 == 48:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 == _b90)
                        _pc0 += 1
                    elif _op80 == 49:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 != _b90)
                        _pc0 += 1
                    elif _op80 == 50:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 < _b90)
                        _pc0 += 1
                    elif _op80 == 51:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 > _b90)
                        _pc0 += 1
                    elif _op80 == 52:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 <= _b90)
                        _pc0 += 1
                    elif _op80 == 53:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 >= _b90)
                        _pc0 += 1
                    elif _op80 == 54:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 is _b90)
                        _pc0 += 1
                    elif _op80 == 55:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 is not _b90)
                        _pc0 += 1
                    elif _op80 == 56:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43 in _b90)
                        _pc0 += 1
                    elif _op80 == 64:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                    elif _op80 == 65:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                    elif _op80 == 66:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                    elif _op80 == 80:
                        _tmp52 = _c0[_pc0 + 1]
                        if _tmp52:
                            _val22 = _stk0[-_tmp52:]
                            del _stk0[-_tmp52:]
                        else:
                            _val22 = []
                        _stk0.append(_stk0.pop()(*_val22))
                        _pc0 += 2
                    elif _op80 == 81:
                        _stk0.append(getattr(_stk0.pop(), _names24[_c0[_pc0 + 1]]))
                        _pc0 += 2
                    elif _op80 == 82:
                        _val22 = _stk0.pop()
                        setattr(_stk0.pop(), _names24[_c0[_pc0 + 1]], _val22)
                        _pc0 += 2
                    elif _op80 == 83:
                        _tmp52 = _c0[_pc0 + 2]
                        _val22 = [_stk0.pop() for _ in range(_tmp52)][::-1]
                        _stk0.append(getattr(_stk0.pop(), _names24[_c0[_pc0 + 1]])(*_val22))
                        _pc0 += 3
                    elif _op80 == 84:
                        _tmp52 = _c0[_pc0 + 1]
                        if _tmp52:
                            _val22 = _stk0[-_tmp52:]
                            del _stk0[-_tmp52:]
                        else:
                            _val22 = []
                        _stk0.append(_val22)
                        _pc0 += 2
                    elif _op80 == 86:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(_a43[_b90])
                        _pc0 += 1
                    elif _op80 == 87:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _val22 = _stk0.pop()
                        _a43[_b90] = _val22
                        _pc0 += 1
                    elif _op80 == 88:
                        _val22 = list(_stk0.pop())
                        if len(_val22) != _c0[_pc0 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk0.extend(reversed(_val22))
                        _pc0 += 2
                    elif _op80 == 89:
                        _tmp52 = _c0[_pc0 + 1]
                        _val22 = {}
                        _q111 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp52)]
                        for _q245, _q382 in reversed(_q111):
                            _val22[_q382] = _q245
                        _stk0.append(_val22)
                        _pc0 += 2
                    elif _op80 == 90:
                        _b90 = _stk0.pop()
                        _a43 = _stk0.pop()
                        _stk0.append(slice(_a43, _b90))
                        _pc0 += 1
                    elif _op80 == 96:
                        _stk0.append(iter(_stk0.pop()))
                        _pc0 += 1
                    elif _op80 == 97:
                        _val22 = next(_stk0[-1], _sent38)
                        if _val22 is _sent38:
                            _stk0.pop()
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        else:
                            _stk0.append(_val22)
                            _pc0 += 3
                    elif _op80 == 112:
                        return _stk0.pop()
                    elif _op80 == 120:
                        _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                        _pc0 += 3
                    elif _op80 == 121:
                        _eh0.pop()
                        _pc0 += 1
                    elif _op80 == 122:
                        _tmp52 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        _c0[_tmp52] ^= _c0[_pc0 + 3] ^ _mb0
                        _pc0 += 4
                    elif _op80 == 123:
                        raise _stk0.pop()
                    elif _op80 == 128:
                        _tmp52 = _loc88[_c0[_pc0 + 2]]
                        if _tmp52 is _unb65:
                            raise UnboundLocalError('cannot access local variable')
                        _regs0[_c0[_pc0 + 1]] = _tmp52
                        _pc0 += 3
                    elif _op80 == 129:
                        _loc88[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                        _pc0 += 3
                    elif _op80 == 130:
                        _stk0.append(_regs0[_c0[_pc0 + 1]])
                        _pc0 += 2
                    elif _op80 == 131:
                        _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op80 == 132:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op80 == 134:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op80 == 144:
                        _shared96[_c0[_pc0 + 1]].append(_stk0.pop())
                        _pc0 += 2
                    elif _op80 == 145:
                        _stk0.append(_shared96[_c0[_pc0 + 1]].pop())
                        _pc0 += 2
                    elif _op80 == 148:
                        _pc0 += 1
                        break
                    elif _op80 == 160:
                        _loc88[_c0[_pc0 + 2]] = _consts24[_c0[_pc0 + 1]]
                        _pc0 += 3
                    elif _op80 == 161:
                        _stk0.append(_stk0[-1])
                        _loc88[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op80 == 254:
                        _pc0 += 1
                    elif _op80 == 255:
                        return _stk0[-1] if _stk0 else None
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        if len(_loc88) != 6:
            return None
        _si64 += 1
    if _si64 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def leap_round(state, a):
    return _vm281808305(state, a)

def _xn748607053(_cs84):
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
    _r17 = (((_cs84[1] * 5 & 18446744073709551615) << 7 | (_cs84[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp93 = _cs84[1] << 17 & 18446744073709551615
    _cs84[2] ^= _cs84[0]
    _cs84[3] ^= _cs84[1]
    _cs84[1] ^= _cs84[2]
    _cs84[0] ^= _cs84[3]
    _cs84[2] ^= _tmp93
    _cs84[3] = (_cs84[3] << 45 | _cs84[3] >> 19) & 18446744073709551615
    return _r17

def _xd748607053(_v076, _v122, _k34):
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
    _delta60 = 2654435769
    _s74 = _delta60 * 32 & 4294967295
    for _ in range(32):
        _v122 = _v122 - ((_v076 << 4 ^ _v076 >> 5) + _v076 ^ _s74 + _k34[_s74 >> 11 & 3]) & 4294967295
        _s74 = _s74 - _delta60 & 4294967295
        _v076 = _v076 - ((_v122 << 4 ^ _v122 >> 5) + _v122 ^ _s74 + _k34[_s74 & 3]) & 4294967295
    return (_v076, _v122)
_ub748607053 = __b0__['object']()

def _cser748607053(_c):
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
            _add(_cser748607053(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init748607053():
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
    _ek1 = (2391791320, 3455067706, 1709305011, 628197147)
    _ed1 = [151, 187, 14, 157, 88, 135, 1, 147, 115, 43, 137, 111, 103, 16, 133, 29]
    for _bi80 in range(0, len(_ed1), 8):
        _v076 = _ed1[_bi80] << 24 | _ed1[_bi80 + 1] << 16 | _ed1[_bi80 + 2] << 8 | _ed1[_bi80 + 3]
        _v122 = _ed1[_bi80 + 4] << 24 | _ed1[_bi80 + 5] << 16 | _ed1[_bi80 + 6] << 8 | _ed1[_bi80 + 7]
        _v076, _v122 = _xd748607053(_v076, _v122, _ek1)
        _c1.extend([_v076 >> 24 & 255, _v076 >> 16 & 255, _v076 >> 8 & 255, _v076 & 255, _v122 >> 24 & 255, _v122 >> 16 & 255, _v122 >> 8 & 255, _v122 & 255])
    _c0 = bytearray()
    _ek0 = (3582074656, 900351984, 663892580, 2173280689)
    _ed0 = [239, 119, 129, 110, 213, 247, 103, 251, 126, 165, 42, 61, 34, 230, 167, 111, 60, 31, 100, 10, 50, 173, 178, 170, 160, 161, 128, 134, 105, 45, 241, 181, 95, 229, 11, 207, 78, 137, 178, 151, 202, 175, 210, 91, 106, 205, 194, 101, 183, 28, 176, 230, 23, 89, 18, 163, 193, 213, 10, 75, 206, 7, 210, 120, 66, 20, 22, 91, 46, 133, 77, 179, 112, 169, 135, 32, 87, 110, 143, 246, 49, 21, 236, 218, 68, 161, 22, 68]
    for _bi80 in range(0, len(_ed0), 8):
        _v076 = _ed0[_bi80] << 24 | _ed0[_bi80 + 1] << 16 | _ed0[_bi80 + 2] << 8 | _ed0[_bi80 + 3]
        _v122 = _ed0[_bi80 + 4] << 24 | _ed0[_bi80 + 5] << 16 | _ed0[_bi80 + 6] << 8 | _ed0[_bi80 + 7]
        _v076, _v122 = _xd748607053(_v076, _v122, _ek0)
        _c0.extend([_v076 >> 24 & 255, _v076 >> 16 & 255, _v076 >> 8 & 255, _v076 & 255, _v122 >> 24 & 255, _v122 >> 16 & 255, _v122 >> 8 & 255, _v122 & 255])
    _c0 = _c0[:87]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 68), (7, 74), (11, 75), (15, 77)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise OSError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'Z\xdd\xbb\xe1\xad\x81\x8f\x14\xe7Y\xdb[u\xdc\x80\x83\x97\x80 L\xde\x8bhPba\x1a>\xf0\x18\xbe\xa8', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'L\xcdlS&|\xc1w\x9eB\x7fw\x07\xd3\xcc\xaa}*\xa8\x94\x89\x7f\xae\xd5\x8eK\xc4Ht\xfc\xe5\xcd'):
        raise OSError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [1394799473046701379, 3302432102999810013, 10055786015020421449, 7076140111008700648]]
    for _bi80 in range(len(_c0)):
        _c0[_bi80] ^= _xn748607053(_cs0) & 255
    _c2 = bytearray()
    _ek2 = (3726188813, 384108683, 69613474, 3612043843)
    _ed2 = [30, 250, 206, 238, 207, 55, 148, 76, 188, 124, 115, 182, 209, 135, 182, 159]
    for _bi80 in range(0, len(_ed2), 8):
        _v076 = _ed2[_bi80] << 24 | _ed2[_bi80 + 1] << 16 | _ed2[_bi80 + 2] << 8 | _ed2[_bi80 + 3]
        _v122 = _ed2[_bi80 + 4] << 24 | _ed2[_bi80 + 5] << 16 | _ed2[_bi80 + 6] << 8 | _ed2[_bi80 + 7]
        _v076, _v122 = _xd748607053(_v076, _v122, _ek2)
        _c2.extend([_v076 >> 24 & 255, _v076 >> 16 & 255, _v076 >> 8 & 255, _v076 & 255, _v122 >> 24 & 255, _v122 >> 16 & 255, _v122 >> 8 & 255, _v122 & 255])
    _ot0 = [41, 110, 174, 222, 33, 27, 103, 215, 224, 217, 160, 198, 228, 172, 219, 192, 96, 89, 22, 221, 138, 136, 220, 98, 122, 51, 101, 4, 191, 123, 147, 233, 241, 94, 114, 46, 163, 100, 166, 141, 75, 56, 246, 59, 38, 119, 93, 140, 68, 28, 48, 54, 190, 170, 60, 145, 148, 42, 165, 11, 73, 204, 167, 162, 185, 202, 181, 175, 6, 65, 47, 211, 177, 142, 35, 44, 120, 87, 20, 86, 0, 77, 7, 107, 231, 23, 81, 154, 171, 150, 31, 234, 85, 113, 206, 126, 210, 1, 156, 124, 117, 242, 83, 253, 79, 152, 108, 151, 247, 5, 121, 252, 58, 39, 144, 232, 104, 34, 26, 157, 74, 186, 24, 25, 69, 84, 32, 21, 239, 10, 223, 159, 179, 99, 194, 244, 236, 71, 207, 49, 146, 161, 196, 183, 63, 106, 55, 67, 226, 29, 240, 13, 9, 133, 189, 230, 255, 164, 105, 82, 149, 15, 30, 109, 61, 180, 235, 197, 8, 143, 16, 176, 95, 153, 53, 201, 248, 12, 2, 80, 19, 184, 237, 251, 155, 40, 132, 249, 116, 64, 188, 199, 225, 169, 195, 115, 97, 92, 57, 70, 135, 168, 205, 213, 212, 111, 238, 72, 245, 91, 137, 50, 209, 3, 227, 17, 45, 250, 18, 182, 158, 36, 178, 52, 229, 187, 208, 218, 88, 14, 76, 102, 66, 203, 112, 90, 128, 127, 254, 62, 125, 193, 78, 43, 173, 134, 243, 129, 131, 200, 214, 216, 139, 118, 130, 37]
    _hm0 = [(84, '_hf0_0'), (129, '_hf0_1'), (3, '_hf0_2'), (17, '_hf0_3'), (88, '_hf0_4')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'\x8eK\x04i\xccVM\x85fZ\xdf\xe4z\xb1\xd3\xba'[j % 16] for j, b in enumerate([234, 46, 98, 73, 147, 62, 43, 181, 57, 106, 247, 151, 86, 221, 255, 217, 162, 37, 40, 14, 224, 50, 97, 245, 74, 40, 243, 140, 86, 211, 255, 207, 167, 113, 14, 73, 184, 107, 41, 222, 22, 113, 238, 185, 112, 145, 186, 220, 174, 63, 62, 31, 241, 37, 22, 168, 18, 96, 130, 223, 30, 212, 191, 154, 253, 16, 41, 29, 246, 11, 71, 165, 3, 54, 172, 129, 64, 199, 238, 225, 211, 65, 36, 26, 226, 55, 61, 245, 3, 52, 187, 204, 12, 152, 232, 200, 235, 63, 113, 27, 162, 118, 61, 174, 84, 80, 187, 129, 28, 145, 140, 210, 232, 123, 91, 88, 228, 37, 97, 233, 74, 57, 243, 138, 86, 214, 255, 222, 162, 59, 40, 27, 224, 62, 97, 231, 74, 47, 246, 222, 112, 145, 191, 225, 234, 16, 116, 66, 254, 11, 16, 184, 20, 1, 187, 191, 10, 154, 226, 231, 211, 112, 118, 12, 184, 35, 63, 235, 70, 42, 244, 215, 112, 213, 182, 220, 174, 20, 108, 15, 252, 9, 127, 173, 21, 118, 179, 200, 25, 157, 189, 150, 233, 103, 96, 69, 188, 122, 63, 169, 14, 118, 189, 200, 15, 152, 233, 176, 174, 39, 95, 13, 151, 38, 102, 180, 59, 7, 226, 151, 84, 193, 188, 202, 166, 98, 63, 27, 169, 34, 56, 247, 8, 122, 175, 207, 72, 187, 183, 223, 232, 107, 91, 1, 170, 102, 18, 182, 78, 41, 243, 136, 86, 210, 255, 212, 162, 44, 40, 13, 224, 38, 97, 247, 74, 50, 243, 134, 86, 196, 250, 128, 132, 107, 102, 84, 191, 120, 61, 234, 22, 114, 246, 223, 27, 140, 160, 148, 254, 36, 116, 65, 229, 109, 62, 171, 7, 42, 175, 129, 20, 213, 251, 219, 163, 41, 45, 82, 190, 51, 57, 240, 20, 52, 255, 148, 81, 128, 217, 222, 235, 45, 36, 54, 164, 48, 125, 218, 82, 114, 172, 200, 22, 157, 176, 150, 224, 103, 99, 69, 168, 122, 61, 169, 20, 118, 183, 200, 24, 157, 166, 147, 180, 65, 36, 29, 241, 50, 22, 245, 77, 107, 130, 223, 12, 140, 191, 211, 253, 63, 44, 26, 226, 38, 34, 245, 78, 115, 246, 238, 90, 216, 181, 154, 226, 46, 106, 65, 186, 127, 108, 184, 18, 96, 173, 133, 19, 194, 182, 154, 216, 42, 104, 28, 169, 19, 63, 247, 9, 40, 247, 195, 15, 223, 163, 219, 237, 32, 36, 4, 165, 37, 32, 228, 18, 57, 183, 195, 83, 187, 243, 201, 160, 46, 124, 29, 169, 56, 41, 173, 20, 63, 169, 129, 8, 194, 182, 222, 166, 61, 45, 64, 247, 36, 40, 241, 19, 40, 177, 196, 10, 154, 225, 176])))
    _consts52 = [0, 17, 3735884599, 1103515245, 4264, 16609, 4297, 4289, 373, 4294966922]
    _names37 = ['N', 'range', 'Q']
    _h = __b0__['__import__']('hmac').new(b'\xa8V\xc3\x10\xd6\xe3l\xe5H\x03\xc0\x870\x0c\xd9\xa3\xe2\xb9t\x0e8>\xbd\xcbc\xeaw\xee\x11\xd9pK', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts52).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names37).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser748607053(_vm748607053.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'X1\x87\x00\xf5\xb7\x92\xd5C\r\xc4\x90\xaci\x9d\x10\x96\x05\xf0\x00\x1e\x17us\x18\x87Nq\n\x85\xc6\x85'):
        raise OSError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {84: _ns0['_hf0_0'], 129: _ns0['_hf0_1'], 3: _ns0['_hf0_2'], 17: _ns0['_hf0_3'], 88: _ns0['_hf0_4']}
    return ([bytes(_c0)], [_ot0], [_dh0], _consts52, _names37, [_mb0])
_vcf748607053 = [None]

def _vm748607053(*_a79):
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
    _sent51 = object()
    _unb93 = _ub748607053
    if _vcf748607053[0] is None:
        _vcf748607053[0] = _init748607053()
    _cb, _ots, _dhs, _consts52, _names37, _mbs = _vcf748607053[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _shared81 = [[] for _ in range(1)]
    _loc37 = list(_a79[:0]) + [_unb93] * 3
    _gl25 = __b0__['globals']()
    _bi80 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _segs = [(0, 6)]
    _si47 = 0
    for _seg_vm13, _seg_n70 in _segs:
        if _seg_vm13 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op69 = _ot0[_c0[_pc0] & 255]
                    if _op69 in _dh0:
                        _pc0 = _dh0[_op69](_stk0, _loc37, _consts52, _names37, _gl25, _c0, _pc0, _regs0, _shared81, _bi80, _unb93)
                        continue
                    if _op69 < 65:
                        if _op69 < 25:
                            if _op69 < 16:
                                if _op69 < 5:
                                    if _op69 < 2:
                                        if _op69 == 1:
                                            _stk0.append(_consts52[_c0[_pc0 + 1]])
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op69 < 4:
                                        if _op69 == 2:
                                            _tmp93 = _loc37[_c0[_pc0 + 1]]
                                            if _tmp93 is _unb93:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk0.append(_tmp93)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op69 == 4:
                                        _tmp93 = _names37[_c0[_pc0 + 1]]
                                        if _tmp93 in _gl25:
                                            _stk0.append(_gl25[_tmp93])
                                        elif _tmp93 in _bi80:
                                            _stk0.append(_bi80[_tmp93])
                                        else:
                                            raise NameError("name '%s' is not defined" % _tmp93)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op69 < 7:
                                    if _op69 < 6:
                                        if _op69 == 5:
                                            _gl25[_names37[_c0[_pc0 + 1]]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op69 == 6:
                                        _stk0.append(_stk0[-1])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 < 8:
                                    if _op69 == 7:
                                        _stk0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 == 8:
                                    _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 < 21:
                                if _op69 < 19:
                                    if _op69 < 18:
                                        if _op69 == 16:
                                            _b34 = _stk0.pop()
                                            _a79 = _stk0.pop()
                                            _stk0.append(_a79 + _b34)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op69 == 18:
                                        _b34 = _stk0.pop()
                                        _a79 = _stk0.pop()
                                        _stk0.append(_a79 * _b34)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 < 20:
                                    if _op69 == 19:
                                        _b34 = _stk0.pop()
                                        _a79 = _stk0.pop()
                                        _stk0.append(_a79 % _b34)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 == 20:
                                    _b34 = _stk0.pop()
                                    _a79 = _stk0.pop()
                                    _stk0.append(_a79 // _b34)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 < 23:
                                if _op69 < 22:
                                    if _op69 == 21:
                                        _b34 = _stk0.pop()
                                        _a79 = _stk0.pop()
                                        _stk0.append(_a79 ** _b34)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 == 22:
                                    _b34 = _stk0.pop()
                                    _a79 = _stk0.pop()
                                    _stk0.append(_a79 ^ _b34)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 < 24:
                                if _op69 == 23:
                                    _b34 = _stk0.pop()
                                    _a79 = _stk0.pop()
                                    _stk0.append(_a79 & _b34)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 == 24:
                                _b34 = _stk0.pop()
                                _a79 = _stk0.pop()
                                _stk0.append(_a79 | _b34)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op69 < 50:
                            if _op69 < 33:
                                if _op69 < 26:
                                    if _op69 == 25:
                                        _b34 = _stk0.pop()
                                        _a79 = _stk0.pop()
                                        _stk0.append(_a79 << _b34)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 < 32:
                                    if _op69 == 26:
                                        _b34 = _stk0.pop()
                                        _a79 = _stk0.pop()
                                        _stk0.append(_a79 >> _b34)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 == 32:
                                    _stk0.append(-_stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 < 48:
                                if _op69 < 34:
                                    if _op69 == 33:
                                        _stk0.append(~_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 == 34:
                                    _stk0.append(not _stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 < 49:
                                if _op69 == 48:
                                    _b34 = _stk0.pop()
                                    _a79 = _stk0.pop()
                                    _stk0.append(_a79 == _b34)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 == 49:
                                _b34 = _stk0.pop()
                                _a79 = _stk0.pop()
                                _stk0.append(_a79 != _b34)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op69 < 54:
                            if _op69 < 52:
                                if _op69 < 51:
                                    if _op69 == 50:
                                        _b34 = _stk0.pop()
                                        _a79 = _stk0.pop()
                                        _stk0.append(_a79 < _b34)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 == 51:
                                    _b34 = _stk0.pop()
                                    _a79 = _stk0.pop()
                                    _stk0.append(_a79 > _b34)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 < 53:
                                if _op69 == 52:
                                    _b34 = _stk0.pop()
                                    _a79 = _stk0.pop()
                                    _stk0.append(_a79 <= _b34)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 == 53:
                                _b34 = _stk0.pop()
                                _a79 = _stk0.pop()
                                _stk0.append(_a79 >= _b34)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op69 < 56:
                            if _op69 < 55:
                                if _op69 == 54:
                                    _b34 = _stk0.pop()
                                    _a79 = _stk0.pop()
                                    _stk0.append(_a79 is _b34)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 == 55:
                                _b34 = _stk0.pop()
                                _a79 = _stk0.pop()
                                _stk0.append(_a79 is not _b34)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op69 < 64:
                            if _op69 == 56:
                                _b34 = _stk0.pop()
                                _a79 = _stk0.pop()
                                _stk0.append(_a79 in _b34)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op69 == 64:
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        else:
                            _pc0 += 1
                    elif _op69 < 121:
                        if _op69 < 86:
                            if _op69 < 81:
                                if _op69 < 66:
                                    if _op69 == 65:
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                                    else:
                                        _pc0 += 1
                                elif _op69 < 80:
                                    if _op69 == 66:
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                                    else:
                                        _pc0 += 1
                                elif _op69 == 80:
                                    _tmp93 = _c0[_pc0 + 1]
                                    if _tmp93:
                                        _val22 = _stk0[-_tmp93:]
                                        del _stk0[-_tmp93:]
                                    else:
                                        _val22 = []
                                    _stk0.append(_stk0.pop()(*_val22))
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op69 < 83:
                                if _op69 < 82:
                                    if _op69 == 81:
                                        _stk0.append(getattr(_stk0.pop(), _names37[_c0[_pc0 + 1]]))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op69 == 82:
                                    _val22 = _stk0.pop()
                                    setattr(_stk0.pop(), _names37[_c0[_pc0 + 1]], _val22)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op69 < 85:
                                if _op69 == 83:
                                    _tmp93 = _c0[_pc0 + 2]
                                    _val22 = [_stk0.pop() for _ in range(_tmp93)][::-1]
                                    _stk0.append(getattr(_stk0.pop(), _names37[_c0[_pc0 + 1]])(*_val22))
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op69 == 85:
                                _tmp93 = _c0[_pc0 + 1]
                                if _tmp93:
                                    _val22 = tuple(_stk0[-_tmp93:])
                                    del _stk0[-_tmp93:]
                                else:
                                    _val22 = ()
                                _stk0.append(_val22)
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op69 < 96:
                            if _op69 < 89:
                                if _op69 < 87:
                                    if _op69 == 86:
                                        _b34 = _stk0.pop()
                                        _a79 = _stk0.pop()
                                        _stk0.append(_a79[_b34])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 == 87:
                                    _b34 = _stk0.pop()
                                    _a79 = _stk0.pop()
                                    _val22 = _stk0.pop()
                                    _a79[_b34] = _val22
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 < 90:
                                if _op69 == 89:
                                    _tmp93 = _c0[_pc0 + 1]
                                    _val22 = {}
                                    _q122 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp93)]
                                    for _q218, _q391 in reversed(_q122):
                                        _val22[_q391] = _q218
                                    _stk0.append(_val22)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op69 == 90:
                                _b34 = _stk0.pop()
                                _a79 = _stk0.pop()
                                _stk0.append(slice(_a79, _b34))
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op69 < 112:
                            if _op69 < 97:
                                if _op69 == 96:
                                    _stk0.append(iter(_stk0.pop()))
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op69 == 97:
                                _val22 = next(_stk0[-1], _sent51)
                                if _val22 is _sent51:
                                    _stk0.pop()
                                    _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                else:
                                    _stk0.append(_val22)
                                    _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op69 < 120:
                            if _op69 == 112:
                                return _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op69 == 120:
                            _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op69 < 134:
                        if _op69 < 130:
                            if _op69 < 123:
                                if _op69 < 122:
                                    if _op69 == 121:
                                        _eh0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op69 == 122:
                                    _tmp93 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                    _c0[_tmp93] ^= _c0[_pc0 + 3] ^ _mb0
                                    _pc0 += 4
                                else:
                                    _pc0 += 1
                            elif _op69 < 128:
                                if _op69 == 123:
                                    raise _stk0.pop()
                                else:
                                    _pc0 += 1
                            elif _op69 == 128:
                                _tmp93 = _loc37[_c0[_pc0 + 2]]
                                if _tmp93 is _unb93:
                                    raise UnboundLocalError('cannot access local variable')
                                _regs0[_c0[_pc0 + 1]] = _tmp93
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op69 < 132:
                            if _op69 < 131:
                                if _op69 == 130:
                                    _stk0.append(_regs0[_c0[_pc0 + 1]])
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op69 == 131:
                                _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op69 < 133:
                            if _op69 == 132:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op69 == 133:
                            _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op69 < 160:
                        if _op69 < 145:
                            if _op69 < 144:
                                if _op69 == 134:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op69 == 144:
                                _shared81[_c0[_pc0 + 1]].append(_stk0.pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op69 < 148:
                            if _op69 == 145:
                                _stk0.append(_shared81[_c0[_pc0 + 1]].pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op69 == 148:
                            _pc0 += 1
                            break
                        else:
                            _pc0 += 1
                    elif _op69 < 254:
                        if _op69 < 161:
                            if _op69 == 160:
                                _loc37[_c0[_pc0 + 2]] = _consts52[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op69 == 161:
                            _stk0.append(_stk0[-1])
                            _loc37[_c0[_pc0 + 1]] = _stk0.pop()
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op69 < 255:
                        if _op69 == 254:
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op69 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        if len(_loc37) != 3:
            return None
        _si47 += 1
    if _si47 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def gen_a():
    return _vm748607053()

def _xn553904550(_cs36):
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
    _r55 = (((_cs36[1] * 5 & 18446744073709551615) << 7 | (_cs36[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp48 = _cs36[1] << 17 & 18446744073709551615
    _cs36[2] ^= _cs36[0]
    _cs36[3] ^= _cs36[1]
    _cs36[1] ^= _cs36[2]
    _cs36[0] ^= _cs36[3]
    _cs36[2] ^= _tmp48
    _cs36[3] = (_cs36[3] << 45 | _cs36[3] >> 19) & 18446744073709551615
    return _r55

def _xd553904550(_v014, _v142, _k88):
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
    _delta42 = 2654435769
    _s36 = _delta42 * 32 & 4294967295
    for _ in range(32):
        _v142 = _v142 - ((_v014 << 4 ^ _v014 >> 5) + _v014 ^ _s36 + _k88[_s36 >> 11 & 3]) & 4294967295
        _s36 = _s36 - _delta42 & 4294967295
        _v014 = _v014 - ((_v142 << 4 ^ _v142 >> 5) + _v142 ^ _s36 + _k88[_s36 & 3]) & 4294967295
    return (_v014, _v142)
_ub553904550 = __b0__['object']()

def _cser553904550(_c):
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
            _add(_cser553904550(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init553904550():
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
        raise RecursionError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise RecursionError()
    _c0 = bytearray()
    _ek0 = (157603468, 2662922926, 1961030402, 1502164415)
    _ed0 = [217, 199, 31, 246, 62, 111, 203, 191, 47, 44, 26, 54, 220, 128, 90, 170, 238, 121, 221, 128, 156, 3, 99, 178, 140, 22, 193, 58, 221, 117, 143, 164, 242, 22, 114, 13, 69, 251, 197, 54, 196, 26, 130, 139, 232, 18, 10, 95, 105, 52, 114, 45, 234, 47, 48, 64, 254, 224, 99, 163, 88, 23, 77, 125, 145, 37, 165, 20, 239, 113, 201, 240, 26, 185, 249, 39, 47, 201, 9, 154, 22, 49, 255, 43, 43, 100, 218, 10, 172, 6, 170, 47, 89, 48, 44, 41, 210, 207, 34, 68, 119, 254, 164, 110, 61, 117, 24, 128, 201, 17, 58, 236, 47, 99, 250, 111, 22, 170, 174, 241, 99, 117, 253, 16, 251, 254, 148, 220, 174, 102, 12, 20, 140, 116, 224, 164, 84, 236, 161, 181, 250, 95, 52, 154, 192, 59, 74, 247, 172, 73, 93, 178, 85, 184, 246, 157, 4, 191, 53, 165, 186, 175, 156, 219, 145, 65, 39, 132, 185, 96, 100, 144, 199, 120, 69, 16, 213, 164, 108, 199, 76, 62, 155, 92, 114, 140, 174, 144, 84, 163, 14, 87, 248, 183, 219, 190, 12, 55, 206, 123, 63, 100, 160, 249, 226, 145, 161, 20, 44, 109, 46, 148, 230, 252, 28, 121, 166, 2, 116, 115, 26, 221, 117, 134, 182, 214, 2, 156, 33, 9, 57, 151, 154, 233, 8, 85, 142, 78, 239, 71, 80, 73, 101, 243, 221, 99, 25, 237, 18, 114, 85, 31, 152, 166, 175, 70, 51, 11, 63, 223, 169, 218, 204, 110, 168, 50, 83, 40, 144, 104, 75, 222, 228, 155, 178, 159, 246, 204, 18, 178, 225, 233, 148, 71, 135, 147, 21, 101]
    for _bi31 in range(0, len(_ed0), 8):
        _v014 = _ed0[_bi31] << 24 | _ed0[_bi31 + 1] << 16 | _ed0[_bi31 + 2] << 8 | _ed0[_bi31 + 3]
        _v142 = _ed0[_bi31 + 4] << 24 | _ed0[_bi31 + 5] << 16 | _ed0[_bi31 + 6] << 8 | _ed0[_bi31 + 7]
        _v014, _v142 = _xd553904550(_v014, _v142, _ek0)
        _c0.extend([_v014 >> 24 & 255, _v014 >> 16 & 255, _v014 >> 8 & 255, _v014 & 255, _v142 >> 24 & 255, _v142 >> 16 & 255, _v142 >> 8 & 255, _v142 & 255])
    _c0 = _c0[:287]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 193), (7, 197), (11, 281)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise RecursionError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'&\xf0\xee\xf59c.\x9a\x867\x88\xc3\xe5\xca\x88\xc4[\xc5\x8e\xef\x8b\x8d\xd6\xcc\x03(JG\xd2\x06\xf1\xa0', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'\x86h]\x0b\xbb\x1b\x18\xfcI\xbd2\xbfrv$\x80G\xa7ezi8\x92\x8d\x11\x12\x8a\x8b\xf5"\xac\x82'):
        raise RecursionError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [5576057004990321858, 13675840188822104914, 6663993976373574535, 15703159131398505375]]
    for _bi31 in range(len(_c0)):
        _c0[_bi31] ^= _xn553904550(_cs0) & 255
    _c1 = bytearray()
    _ek1 = (274297875, 3739944460, 1931486985, 1572171322)
    _ed1 = [166, 201, 198, 21, 165, 125, 42, 98]
    for _bi31 in range(0, len(_ed1), 8):
        _v014 = _ed1[_bi31] << 24 | _ed1[_bi31 + 1] << 16 | _ed1[_bi31 + 2] << 8 | _ed1[_bi31 + 3]
        _v142 = _ed1[_bi31 + 4] << 24 | _ed1[_bi31 + 5] << 16 | _ed1[_bi31 + 6] << 8 | _ed1[_bi31 + 7]
        _v014, _v142 = _xd553904550(_v014, _v142, _ek1)
        _c1.extend([_v014 >> 24 & 255, _v014 >> 16 & 255, _v014 >> 8 & 255, _v014 & 255, _v142 >> 24 & 255, _v142 >> 16 & 255, _v142 >> 8 & 255, _v142 & 255])
    _ot0 = [175, 37, 27, 192, 21, 189, 183, 4, 52, 232, 31, 0, 5, 104, 91, 166, 209, 113, 172, 216, 12, 76, 42, 45, 95, 14, 253, 244, 86, 147, 99, 38, 35, 210, 144, 93, 110, 16, 107, 169, 125, 167, 18, 130, 155, 17, 138, 224, 215, 80, 195, 106, 217, 88, 157, 162, 249, 33, 23, 75, 92, 77, 227, 24, 152, 174, 62, 170, 101, 153, 98, 121, 219, 117, 74, 65, 57, 228, 245, 72, 187, 135, 205, 41, 118, 129, 6, 84, 63, 173, 64, 240, 171, 185, 26, 71, 197, 28, 177, 221, 127, 48, 34, 116, 176, 44, 3, 212, 15, 105, 254, 10, 69, 182, 184, 79, 235, 252, 141, 140, 156, 124, 196, 134, 112, 7, 53, 109, 163, 111, 103, 180, 70, 85, 96, 90, 239, 214, 236, 66, 234, 81, 226, 204, 131, 22, 123, 1, 136, 132, 222, 150, 231, 146, 193, 11, 126, 9, 207, 137, 122, 164, 120, 181, 243, 202, 61, 148, 59, 60, 68, 39, 49, 238, 19, 29, 233, 178, 100, 78, 223, 142, 97, 133, 251, 58, 201, 115, 50, 237, 247, 194, 108, 213, 13, 43, 208, 149, 145, 73, 198, 2, 114, 186, 206, 139, 161, 203, 218, 36, 119, 8, 46, 160, 229, 30, 188, 25, 190, 246, 128, 230, 40, 102, 20, 89, 168, 56, 179, 87, 67, 54, 51, 199, 143, 248, 159, 220, 82, 165, 83, 151, 191, 158, 255, 200, 242, 211, 241, 94, 250, 47, 225, 55, 154, 32]
    _hm0 = [(22, '_hf0_0'), (89, '_hf0_1'), (90, '_hf0_2'), (6, '_hf0_3'), (96, '_hf0_4'), (88, '_hf0_5')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'\xb1\xa1\xf1;\x7fm\xfc\xb7\x02\xd44\xfc\xda\xbdHV'[j % 16] for j, b in enumerate([213, 196, 151, 27, 32, 5, 154, 135, 93, 228, 28, 143, 246, 209, 100, 53, 157, 207, 221, 92, 83, 9, 208, 199, 46, 166, 24, 148, 246, 223, 100, 35, 152, 155, 251, 27, 29, 80, 143, 153, 114, 187, 68, 212, 243, 134, 41, 107, 194, 143, 129, 84, 15, 69, 213, 140, 113, 250, 85, 140, 170, 216, 38, 50, 153, 192, 175, 89, 86, 86, 142, 210, 118, 161, 70, 146, 250, 205, 99, 103, 187, 197, 148, 93, 95, 50, 148, 209, 50, 139, 5, 212, 169, 145, 36, 122, 210, 141, 159, 23, 24, 65, 152, 155, 114, 248, 70, 208, 178, 145, 42, 122, 196, 136, 203, 49, 95, 25, 193, 211, 89, 164, 31, 205, 135, 134, 62, 107, 202, 220, 251, 27, 14, 80, 167, 159, 113, 250, 68, 147, 170, 149, 97, 122, 194, 143, 129, 84, 15, 69, 213, 158, 34, 178, 91, 142, 250, 226, 104, 63, 223, 129, 131, 90, 17, 10, 153, 159, 118, 253, 105, 246, 250, 219, 39, 36, 145, 215, 144, 87, 83, 6, 153, 206, 34, 189, 90, 220, 168, 216, 62, 51, 195, 210, 148, 95, 87, 28, 213, 141, 116, 143, 95, 153, 163, 224, 117, 32, 208, 205, 251, 27, 12, 67, 157, 199, 114, 177, 90, 152, 242, 203, 97, 109, 195, 196, 133, 78, 13, 3, 220, 199, 41, 230, 62, 152, 191, 219, 104, 9, 217, 199, 193, 100, 77, 69, 143, 155, 110, 248, 87, 208, 180, 145, 47, 122, 213, 141, 129, 23, 13, 65, 148, 155, 96, 248, 65, 213, 224, 183, 104, 52, 140, 210, 223, 75, 16, 29, 212, 158, 57, 181, 9, 143, 244, 205, 39, 38, 153, 136, 202, 72, 81, 12, 140, 199, 103, 186, 80, 212, 169, 209, 33, 53, 212, 137, 144, 23, 29, 68, 213, 140, 112, 177, 64, 137, 168, 211, 104, 38, 154, 144, 251, 95, 26, 11, 220, 232, 106, 178, 4, 163, 233, 149, 59, 122, 221, 141, 146, 23, 17, 65, 155, 155, 102, 248, 68, 208, 168, 145, 32, 122, 211, 141, 132, 18, 69, 103, 220, 196, 44, 181, 68, 140, 191, 211, 44, 126, 194, 250, 220, 10, 34, 68, 199, 197, 103, 160, 65, 142, 180, 157, 56, 125, 128, 171, 149, 94, 25, 77, 163, 223, 100, 228, 107, 200, 242, 206, 100, 58, 157, 194, 221, 85, 83, 10, 208, 211, 46, 164, 24, 142, 246, 213, 100, 52, 157, 212, 216, 1, 117, 77, 143, 153, 99, 164, 68, 153, 180, 217, 96, 63, 197, 196, 131, 19, 12, 67, 140, 216, 114, 252, 29, 213, 243, 134, 58, 51, 197, 212, 131, 85, 95, 29, 215, 134, 8, 176, 81, 154, 250, 226, 32, 48, 129, 254, 196, 19, 12, 65, 144, 155, 97, 248, 90, 208, 189, 145, 44, 122, 193, 141, 131, 23, 23, 65, 158, 155, 119, 253, 14, 246, 250, 201, 117, 50, 234, 209, 218, 10, 34, 86, 138, 138, 110, 189, 71, 136, 242, 206, 102, 38, 222, 209, 217, 18, 86, 103, 220, 222, 100, 244, 88, 153, 180, 149, 62, 127, 144, 156, 133, 1, 13, 12, 149, 196, 103, 244, 98, 157, 182, 200, 45, 19, 195, 211, 158, 73, 87, 74, 137, 217, 114, 181, 87, 151, 250, 208, 33, 37, 220, 192, 133, 88, 23, 74, 213, 189, 34, 167, 26, 153, 162, 201, 45, 56, 213, 137, 131, 94, 9, 8, 142, 196, 103, 176, 28, 138, 243, 148, 115, 36, 212, 213, 132, 73, 17, 77, 140, 156, 48, 222])))
    _consts87 = [b'\x89', 'utf-8', None, 0, 31, 813, 808, b'!\xd7\xa61\x12', b'G\xbb\xc7Vi', 1, 1547, 1548, b'=', b'@', 11641991, 2117]
    _names59 = ['_sd', 'decode', 'len', 'EXPECTED', 'gen_a', 'N', 'range', 'ord', 'Q', 'leap_round']
    _h = __b0__['__import__']('hmac').new(b'L\xb6z\xef\x8cg\x8d\x1cg1\x1a@\x9e\xa3Jy\xb3\xb5%\xa4\xe4X\xaf\xaf\x86w\xad\xe3\xd1\xf2\x1c\x0b', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts87).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names59).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser553904550(_vm553904550.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'TPH\x0b\n\xed\x8f\xef\xf8i\x85\x9e\x95&\x82\xa5\xedo\xca\x88\xc4P\xab:B[k\xf27\xc2`\x94'):
        raise RecursionError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {22: _ns0['_hf0_0'], 89: _ns0['_hf0_1'], 90: _ns0['_hf0_2'], 6: _ns0['_hf0_3'], 96: _ns0['_hf0_4'], 88: _ns0['_hf0_5']}
    return ([bytes(_c0)], [_ot0], [_dh0], _consts87, _names59, [_mb0])
_vcf553904550 = [None]

def _vm553904550(*_a68):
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
        raise RecursionError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise RecursionError()
    _sent26 = object()
    _unb89 = _ub553904550
    if _vcf553904550[0] is None:
        _vcf553904550[0] = _init553904550()
    _cb, _ots, _dhs, _consts87, _names59, _mbs = _vcf553904550[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _shared40 = [[] for _ in range(1)]
    _loc73 = list(_a68[:1]) + [_unb89] * 8
    _gl98 = __b0__['globals']()
    _bi31 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _segs = [(0, 20)]
    _si54 = 0
    for _seg_vm68, _seg_n65 in _segs:
        if _seg_vm68 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op16 = _ot0[_c0[_pc0] & 255]
                    if _op16 in _dh0:
                        _pc0 = _dh0[_op16](_stk0, _loc73, _consts87, _names59, _gl98, _c0, _pc0, _regs0, _shared40, _bi31, _unb89)
                        continue
                    if _op16 == 1:
                        _stk0.append(_consts87[_c0[_pc0 + 1]])
                        _pc0 += 2
                    elif _op16 == 2:
                        _tmp48 = _loc73[_c0[_pc0 + 1]]
                        if _tmp48 is _unb89:
                            raise UnboundLocalError('cannot access local variable')
                        _stk0.append(_tmp48)
                        _pc0 += 2
                    elif _op16 == 3:
                        _loc73[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op16 == 4:
                        _tmp48 = _names59[_c0[_pc0 + 1]]
                        if _tmp48 in _gl98:
                            _stk0.append(_gl98[_tmp48])
                        elif _tmp48 in _bi31:
                            _stk0.append(_bi31[_tmp48])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp48)
                        _pc0 += 2
                    elif _op16 == 5:
                        _gl98[_names59[_c0[_pc0 + 1]]] = _stk0.pop()
                        _pc0 += 2
                    elif _op16 == 7:
                        _stk0.pop()
                        _pc0 += 1
                    elif _op16 == 8:
                        _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                        _pc0 += 1
                    elif _op16 == 16:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 + _b95)
                        _pc0 += 1
                    elif _op16 == 17:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 - _b95)
                        _pc0 += 1
                    elif _op16 == 18:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 * _b95)
                        _pc0 += 1
                    elif _op16 == 19:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 % _b95)
                        _pc0 += 1
                    elif _op16 == 20:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 // _b95)
                        _pc0 += 1
                    elif _op16 == 21:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 ** _b95)
                        _pc0 += 1
                    elif _op16 == 23:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 & _b95)
                        _pc0 += 1
                    elif _op16 == 24:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 | _b95)
                        _pc0 += 1
                    elif _op16 == 25:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 << _b95)
                        _pc0 += 1
                    elif _op16 == 26:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 >> _b95)
                        _pc0 += 1
                    elif _op16 == 32:
                        _stk0.append(-_stk0.pop())
                        _pc0 += 1
                    elif _op16 == 33:
                        _stk0.append(~_stk0.pop())
                        _pc0 += 1
                    elif _op16 == 34:
                        _stk0.append(not _stk0.pop())
                        _pc0 += 1
                    elif _op16 == 48:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 == _b95)
                        _pc0 += 1
                    elif _op16 == 49:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 != _b95)
                        _pc0 += 1
                    elif _op16 == 50:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 < _b95)
                        _pc0 += 1
                    elif _op16 == 51:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 > _b95)
                        _pc0 += 1
                    elif _op16 == 52:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 <= _b95)
                        _pc0 += 1
                    elif _op16 == 53:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 >= _b95)
                        _pc0 += 1
                    elif _op16 == 54:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 is _b95)
                        _pc0 += 1
                    elif _op16 == 55:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 is not _b95)
                        _pc0 += 1
                    elif _op16 == 56:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68 in _b95)
                        _pc0 += 1
                    elif _op16 == 64:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                    elif _op16 == 65:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                    elif _op16 == 66:
                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                    elif _op16 == 80:
                        _tmp48 = _c0[_pc0 + 1]
                        if _tmp48:
                            _val78 = _stk0[-_tmp48:]
                            del _stk0[-_tmp48:]
                        else:
                            _val78 = []
                        _stk0.append(_stk0.pop()(*_val78))
                        _pc0 += 2
                    elif _op16 == 81:
                        _stk0.append(getattr(_stk0.pop(), _names59[_c0[_pc0 + 1]]))
                        _pc0 += 2
                    elif _op16 == 82:
                        _val78 = _stk0.pop()
                        setattr(_stk0.pop(), _names59[_c0[_pc0 + 1]], _val78)
                        _pc0 += 2
                    elif _op16 == 83:
                        _tmp48 = _c0[_pc0 + 2]
                        _val78 = [_stk0.pop() for _ in range(_tmp48)][::-1]
                        _stk0.append(getattr(_stk0.pop(), _names59[_c0[_pc0 + 1]])(*_val78))
                        _pc0 += 3
                    elif _op16 == 84:
                        _tmp48 = _c0[_pc0 + 1]
                        if _tmp48:
                            _val78 = _stk0[-_tmp48:]
                            del _stk0[-_tmp48:]
                        else:
                            _val78 = []
                        _stk0.append(_val78)
                        _pc0 += 2
                    elif _op16 == 85:
                        _tmp48 = _c0[_pc0 + 1]
                        if _tmp48:
                            _val78 = tuple(_stk0[-_tmp48:])
                            del _stk0[-_tmp48:]
                        else:
                            _val78 = ()
                        _stk0.append(_val78)
                        _pc0 += 2
                    elif _op16 == 86:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _stk0.append(_a68[_b95])
                        _pc0 += 1
                    elif _op16 == 87:
                        _b95 = _stk0.pop()
                        _a68 = _stk0.pop()
                        _val78 = _stk0.pop()
                        _a68[_b95] = _val78
                        _pc0 += 1
                    elif _op16 == 97:
                        _val78 = next(_stk0[-1], _sent26)
                        if _val78 is _sent26:
                            _stk0.pop()
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        else:
                            _stk0.append(_val78)
                            _pc0 += 3
                    elif _op16 == 112:
                        return _stk0.pop()
                    elif _op16 == 120:
                        _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                        _pc0 += 3
                    elif _op16 == 121:
                        _eh0.pop()
                        _pc0 += 1
                    elif _op16 == 122:
                        _tmp48 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        _c0[_tmp48] ^= _c0[_pc0 + 3] ^ _mb0
                        _pc0 += 4
                    elif _op16 == 123:
                        raise _stk0.pop()
                    elif _op16 == 128:
                        _tmp48 = _loc73[_c0[_pc0 + 2]]
                        if _tmp48 is _unb89:
                            raise UnboundLocalError('cannot access local variable')
                        _regs0[_c0[_pc0 + 1]] = _tmp48
                        _pc0 += 3
                    elif _op16 == 129:
                        _loc73[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                        _pc0 += 3
                    elif _op16 == 130:
                        _stk0.append(_regs0[_c0[_pc0 + 1]])
                        _pc0 += 2
                    elif _op16 == 131:
                        _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op16 == 132:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op16 == 133:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op16 == 134:
                        _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                        _pc0 += 3
                    elif _op16 == 144:
                        _shared40[_c0[_pc0 + 1]].append(_stk0.pop())
                        _pc0 += 2
                    elif _op16 == 145:
                        _stk0.append(_shared40[_c0[_pc0 + 1]].pop())
                        _pc0 += 2
                    elif _op16 == 148:
                        _pc0 += 1
                        break
                    elif _op16 == 160:
                        _loc73[_c0[_pc0 + 2]] = _consts87[_c0[_pc0 + 1]]
                        _pc0 += 3
                    elif _op16 == 161:
                        _stk0.append(_stk0[-1])
                        _loc73[_c0[_pc0 + 1]] = _stk0.pop()
                        _pc0 += 2
                    elif _op16 == 254:
                        _pc0 += 1
                    elif _op16 == 255:
                        return _stk0[-1] if _stk0 else None
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        if len(_loc73) != 9:
            return None
        _si54 += 1
    if _si54 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def check_flag(user_input: str) -> int:
    return _vm553904550(user_input)
if __name__ == _sd(b'^\xaf\xddB\x0b\xc1k2', b'\x01\xf0\xb0#b\xaf4m').decode('utf-8'):
    init()
    user = input(_sd(b'\xe2H\x98#\x8b\xa9\xf4i?\xb8._\x91\xd4\x02r', b'\xa7&\xecF\xf9\x89\x80\x01Z\x98H3\xf0\xb38R').decode('utf-8'))
    if check_flag(user):
        print(_sd(b'/u<j\xf0$\xf1\x0c', b'l\x1aN\x18\x95G\x85-').decode('utf-8'))
    else:
        print(_sd(b'B\x8e\xe1|\x02s', b'\x15\xfc\x8e\x12e]').decode('utf-8'))