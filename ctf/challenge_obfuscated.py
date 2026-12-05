__b0__ = __builtins__.__dict__ if hasattr(__builtins__, '__dict__') else __builtins__
__b0__['__import__']('sys').setrecursionlimit(__b0__['max'](__b0__['__import__']('sys').getrecursionlimit(), 4000))

def _sd(d, k):
    X1 = __b0__
    return X1['bytes']([X2 ^ X3 for X2, X3 in X1['zip'](d, k)])

def _xn278834434(_cs28):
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
    _r88 = (((_cs28[1] * 5 & 18446744073709551615) << 7 | (_cs28[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp74 = _cs28[1] << 17 & 18446744073709551615
    _cs28[2] ^= _cs28[0]
    _cs28[3] ^= _cs28[1]
    _cs28[1] ^= _cs28[2]
    _cs28[0] ^= _cs28[3]
    _cs28[2] ^= _tmp74
    _cs28[3] = (_cs28[3] << 45 | _cs28[3] >> 19) & 18446744073709551615
    return _r88

def _xd278834434(_v057, _v153, _k53):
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
    _delta24 = 2654435769
    _s47 = _delta24 * 32 & 4294967295
    for _ in range(32):
        _v153 = _v153 - ((_v057 << 4 ^ _v057 >> 5) + _v057 ^ _s47 + _k53[_s47 >> 11 & 3]) & 4294967295
        _s47 = _s47 - _delta24 & 4294967295
        _v057 = _v057 - ((_v153 << 4 ^ _v153 >> 5) + _v153 ^ _s47 + _k53[_s47 & 3]) & 4294967295
    return (_v057, _v153)
_ub278834434 = __b0__['object']()

def _cser278834434(_c):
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
            _add(_cser278834434(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init278834434():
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
    _ek1 = (915411413, 3378321805, 1777386752, 779146429)
    _ed1 = [34, 30, 148, 230, 161, 15, 106, 146]
    for _bi82 in range(0, len(_ed1), 8):
        _v057 = _ed1[_bi82] << 24 | _ed1[_bi82 + 1] << 16 | _ed1[_bi82 + 2] << 8 | _ed1[_bi82 + 3]
        _v153 = _ed1[_bi82 + 4] << 24 | _ed1[_bi82 + 5] << 16 | _ed1[_bi82 + 6] << 8 | _ed1[_bi82 + 7]
        _v057, _v153 = _xd278834434(_v057, _v153, _ek1)
        _c1.extend([_v057 >> 24 & 255, _v057 >> 16 & 255, _v057 >> 8 & 255, _v057 & 255, _v153 >> 24 & 255, _v153 >> 16 & 255, _v153 >> 8 & 255, _v153 & 255])
    _c1 = _c1[:4]
    _cz1 = bytearray(_c1)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz1)) or (_mp[1] >= len(_cz1)):
            raise RecursionError()
        _cz1[_mp[0]] = 0
        _cz1[_mp[1]] = 0
    _iv1 = __b0__['__import__']('hmac').new(b"R\xe4\xdap\xe6r\x0f\xca\xa4\xda\x1e\x98@l\x18\x9c$'\x9e\x98Q\xd5\x81B\x04\x13o\xebW\x13\xc1f", bytes([1]) + bytes(_cz1), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv1, b'\x83\xa6\xe4\x8a\xa8F\xfd\xa7.\x90\xd5\xb4\x97HB\xe6\x10I+\x968\x8bq&{\xc9\xcd\x1a\xc7\x07\x95\xe1'):
        raise RecursionError()
    _mb1 = _iv1[0] % 255 + 1
    _cs1 = [w ^ int.from_bytes(_iv1[:8], 'little') for w in [8871281993411835, 15386999221870019397, 7240950748492416714, 74486092694398794]]
    for _bi82 in range(len(_c1)):
        _c1[_bi82] ^= _xn278834434(_cs1) & 255
    _c3 = bytearray()
    _ek3 = (1036892246, 441669301, 2048742764, 430051420)
    _ed3 = [141, 55, 23, 151, 6, 7, 46, 211, 58, 20, 96, 122, 215, 82, 59, 230]
    for _bi82 in range(0, len(_ed3), 8):
        _v057 = _ed3[_bi82] << 24 | _ed3[_bi82 + 1] << 16 | _ed3[_bi82 + 2] << 8 | _ed3[_bi82 + 3]
        _v153 = _ed3[_bi82 + 4] << 24 | _ed3[_bi82 + 5] << 16 | _ed3[_bi82 + 6] << 8 | _ed3[_bi82 + 7]
        _v057, _v153 = _xd278834434(_v057, _v153, _ek3)
        _c3.extend([_v057 >> 24 & 255, _v057 >> 16 & 255, _v057 >> 8 & 255, _v057 & 255, _v153 >> 24 & 255, _v153 >> 16 & 255, _v153 >> 8 & 255, _v153 & 255])
    _c0 = bytearray()
    _ek0 = (4242696528, 1046762596, 1256279158, 2032646755)
    _ed0 = [145, 188, 0, 168, 242, 108, 35, 48, 29, 239, 80, 108, 178, 93, 120, 20, 48, 136, 186, 199, 59, 50, 211, 253, 78, 38, 96, 190, 137, 209, 103, 120, 67, 207, 187, 114, 2, 110, 234, 111, 210, 184, 100, 148, 101, 221, 18, 34, 139, 115, 232, 1, 116, 238, 223, 37, 93, 142, 167, 208, 190, 9, 131, 139, 58, 64, 215, 31, 200, 161, 46, 217, 249, 245, 26, 7, 66, 207, 176, 1, 225, 255, 121, 29, 117, 230, 139, 87, 229, 43, 79, 89, 184, 57, 77, 19, 146, 84, 97, 231, 6, 0, 248, 170, 176, 47, 120, 9, 247, 16, 15, 41, 107, 78, 187, 47, 103, 1, 98, 159, 219, 162, 176, 182, 109, 78, 17, 143, 114, 249, 49, 35, 51, 211, 169, 44, 125, 192, 157, 138, 99, 226, 200, 16, 169, 224, 89, 49, 195, 235, 76, 7, 165, 146, 30, 183, 217, 104, 76, 232]
    for _bi82 in range(0, len(_ed0), 8):
        _v057 = _ed0[_bi82] << 24 | _ed0[_bi82 + 1] << 16 | _ed0[_bi82 + 2] << 8 | _ed0[_bi82 + 3]
        _v153 = _ed0[_bi82 + 4] << 24 | _ed0[_bi82 + 5] << 16 | _ed0[_bi82 + 6] << 8 | _ed0[_bi82 + 7]
        _v057, _v153 = _xd278834434(_v057, _v153, _ek0)
        _c0.extend([_v057 >> 24 & 255, _v057 >> 16 & 255, _v057 >> 8 & 255, _v057 & 255, _v153 >> 24 & 255, _v153 >> 16 & 255, _v153 >> 8 & 255, _v153 & 255])
    _c0 = _c0[:156]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 111), (7, 119), (11, 134), (15, 149)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise RecursionError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b"R\xe4\xdap\xe6r\x0f\xca\xa4\xda\x1e\x98@l\x18\x9c$'\x9e\x98Q\xd5\x81B\x04\x13o\xebW\x13\xc1f", bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'\x90^\xfc\xa0)\xbd\x1f\xb4\x16\xc3\xf4kDv\x19\xaf\xd3\xe67c\t,\xe6\xf2\xdezb\xd6\x82b\xe3<'):
        raise RecursionError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [12583588824232562118, 3391653335159295193, 9742891011286351911, 10299660390189139900]]
    for _bi82 in range(len(_c0)):
        _c0[_bi82] ^= _xn278834434(_cs0) & 255
    _c2 = bytearray()
    _ek2 = (3975943070, 3618111178, 557910074, 1237486265)
    _ed2 = [222, 29, 249, 65, 56, 92, 217, 43]
    for _bi82 in range(0, len(_ed2), 8):
        _v057 = _ed2[_bi82] << 24 | _ed2[_bi82 + 1] << 16 | _ed2[_bi82 + 2] << 8 | _ed2[_bi82 + 3]
        _v153 = _ed2[_bi82 + 4] << 24 | _ed2[_bi82 + 5] << 16 | _ed2[_bi82 + 6] << 8 | _ed2[_bi82 + 7]
        _v057, _v153 = _xd278834434(_v057, _v153, _ek2)
        _c2.extend([_v057 >> 24 & 255, _v057 >> 16 & 255, _v057 >> 8 & 255, _v057 & 255, _v153 >> 24 & 255, _v153 >> 16 & 255, _v153 >> 8 & 255, _v153 & 255])
    _c2 = _c2[:6]
    _cz2 = bytearray(_c2)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz2)) or (_mp[1] >= len(_cz2)):
            raise RecursionError()
        _cz2[_mp[0]] = 0
        _cz2[_mp[1]] = 0
    _iv2 = __b0__['__import__']('hmac').new(b"R\xe4\xdap\xe6r\x0f\xca\xa4\xda\x1e\x98@l\x18\x9c$'\x9e\x98Q\xd5\x81B\x04\x13o\xebW\x13\xc1f", bytes([2]) + bytes(_cz2), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv2, b'M\xc2\x894b\xa5\xf7\xf4u\x85\xbd!\xfd\t\xadWQ+\xbdWH\xd4$\xb4$f\xa0\xa0M\x00)J'):
        raise RecursionError()
    _mb2 = _iv2[0] % 255 + 1
    _cs2 = [w ^ int.from_bytes(_iv2[:8], 'little') for w in [15778751761902694645, 4726142940468802492, 9733849576836650250, 10254624688482082114]]
    for _bi82 in range(len(_c2)):
        _c2[_bi82] ^= _xn278834434(_cs2) & 255
    _ot0 = [222, 116, 234, 168, 75, 215, 143, 5, 25, 230, 171, 106, 92, 146, 135, 37, 154, 94, 235, 39, 178, 247, 69, 252, 85, 108, 149, 129, 10, 240, 48, 243, 217, 68, 182, 12, 4, 152, 186, 96, 165, 227, 185, 242, 101, 212, 95, 77, 164, 33, 20, 201, 6, 183, 176, 54, 177, 28, 21, 172, 87, 220, 65, 167, 206, 63, 169, 125, 255, 45, 72, 91, 184, 244, 226, 103, 163, 253, 46, 15, 203, 123, 31, 159, 13, 145, 117, 52, 246, 161, 237, 121, 155, 228, 122, 202, 24, 140, 192, 102, 156, 141, 254, 194, 11, 97, 195, 36, 208, 238, 251, 160, 205, 245, 34, 144, 61, 114, 59, 239, 162, 224, 107, 209, 126, 8, 231, 110, 88, 16, 158, 219, 136, 248, 200, 67, 70, 60, 196, 22, 174, 134, 175, 139, 49, 26, 56, 71, 137, 32, 29, 51, 142, 47, 86, 119, 44, 9, 221, 210, 109, 130, 41, 148, 14, 42, 64, 223, 40, 218, 7, 66, 187, 193, 115, 79, 2, 181, 111, 57, 76, 191, 241, 83, 30, 112, 73, 151, 207, 204, 229, 147, 250, 188, 197, 216, 80, 124, 233, 120, 1, 89, 166, 3, 173, 19, 17, 58, 78, 84, 55, 170, 113, 213, 118, 90, 82, 35, 131, 190, 150, 179, 81, 180, 43, 133, 18, 236, 27, 128, 98, 199, 132, 225, 153, 100, 62, 23, 214, 189, 157, 104, 232, 93, 50, 53, 127, 38, 198, 249, 0, 211, 138, 74, 105, 99]
    _hm0 = [(56, '_hf0_0'), (18, '_hf0_1'), (1, '_hf0_2'), (128, '_hf0_3')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'eQg\x11\x11\xeaR\xf9\x9a\xf9u\x1dA8\xc9\x9f'[j % 16] for j, b in enumerate([1, 52, 1, 49, 78, 130, 52, 201, 197, 201, 93, 110, 109, 84, 229, 252, 73, 63, 75, 118, 61, 142, 126, 137, 182, 139, 89, 117, 109, 90, 229, 234, 76, 107, 109, 49, 115, 215, 33, 215, 234, 150, 5, 53, 104, 3, 168, 162, 22, 127, 23, 126, 97, 194, 123, 194, 233, 215, 20, 109, 49, 93, 167, 251, 77, 48, 71, 120, 127, 202, 48, 208, 161, 139, 16, 105, 52, 74, 167, 191, 21, 122, 86, 27, 117, 143, 52, 217, 197, 145, 19, 45, 30, 9, 225, 236, 73, 61, 75, 114, 61, 132, 126, 158, 182, 157, 89, 109, 109, 74, 229, 247, 73, 51, 75, 100, 56, 208, 88, 217, 248, 196, 6, 51, 49, 87, 185, 183, 76, 106, 6, 44, 98, 196, 34, 150, 234, 209, 92, 38, 50, 22, 168, 239, 21, 52, 9, 117, 57, 139, 120, 155, 179, 194, 7, 120, 53, 77, 187, 241, 69, 33, 76, 32, 27, 142, 55, 159, 186, 166, 29, 123, 113, 103, 251, 183, 22, 125, 11, 61, 114, 198, 60, 213, 253, 213, 17, 49, 49, 20, 187, 179, 13, 125, 5, 61, 100, 195, 104, 243, 186, 138, 91, 124, 49, 72, 172, 241, 1, 121, 4, 74, 117, 177, 34, 210, 171, 164, 40, 52, 122, 74, 172, 235, 16, 35, 9, 49, 97, 193, 96, 243, 254, 156, 19, 61, 30, 80, 175, 175, 58, 98, 79, 98, 61, 134, 126, 154, 182, 151, 89, 122, 109, 92, 229, 239, 73, 35, 75, 121, 61, 136, 126, 140, 179, 195, 127, 61, 53, 5, 173, 196, 21, 122, 85, 76, 42, 156, 111, 149, 193, 141, 40, 23, 97, 81, 175, 191, 19, 113, 14, 98, 49, 159, 104, 139, 251, 144, 6, 120, 97, 109, 167, 253, 10, 36, 9, 117, 93, 133, 49, 152, 246, 188, 7, 111, 46, 74, 225, 184, 16, 63, 5, 126, 100, 132, 54, 222, 179, 243, 85, 111, 26, 92, 146, 239, 78, 96, 58, 76, 44, 156, 105, 139, 255, 141, 0, 111, 47, 24, 185, 180, 86, 91])))
    _ot1 = [93, 7, 248, 187, 150, 100, 20, 89, 90, 1, 105, 171, 142, 161, 88, 230, 163, 10, 14, 197, 205, 41, 25, 75, 184, 164, 199, 229, 234, 99, 214, 231, 35, 135, 45, 156, 85, 114, 219, 2, 136, 74, 119, 193, 92, 87, 244, 239, 249, 5, 198, 124, 0, 111, 36, 96, 162, 11, 140, 169, 50, 176, 158, 40, 118, 254, 27, 168, 210, 216, 29, 8, 31, 191, 255, 182, 138, 65, 235, 226, 130, 62, 189, 131, 139, 125, 68, 58, 165, 26, 60, 80, 215, 145, 251, 243, 253, 195, 147, 123, 21, 95, 143, 64, 57, 56, 103, 227, 238, 245, 117, 204, 180, 212, 192, 122, 190, 115, 97, 109, 209, 213, 194, 82, 201, 49, 61, 240, 78, 47, 222, 134, 160, 141, 148, 218, 116, 208, 177, 129, 170, 188, 247, 13, 84, 250, 132, 16, 110, 23, 151, 144, 12, 137, 30, 228, 24, 72, 152, 252, 53, 55, 186, 179, 52, 237, 172, 22, 94, 133, 181, 127, 225, 185, 28, 232, 217, 233, 126, 167, 236, 241, 32, 107, 37, 246, 166, 3, 34, 38, 112, 207, 200, 121, 54, 206, 108, 173, 202, 9, 18, 42, 174, 17, 223, 69, 159, 153, 77, 67, 19, 104, 4, 113, 106, 102, 86, 98, 211, 39, 73, 128, 224, 157, 48, 83, 71, 6, 59, 46, 120, 155, 175, 70, 91, 81, 149, 221, 79, 220, 242, 203, 76, 63, 66, 146, 33, 178, 44, 154, 101, 15, 51, 196, 183, 43]
    _hm1 = [(52, '_hf1_0'), (254, '_hf1_1'), (1, '_hf1_2')]
    _ns1 = {}
    _ns1['__builtins__'] = __b0__
    _hs1 = bytes((b ^ b'C/\x8b6O3@]\x15\xd2H\x17\xfc\xc1s\x18'[j % 16] for j, b in enumerate([39, 74, 237, 22, 16, 91, 38, 108, 74, 226, 96, 100, 208, 173, 95, 123, 111, 65, 167, 81, 99, 87, 108, 45, 57, 160, 100, 127, 208, 163, 95, 109, 106, 21, 129, 22, 45, 14, 51, 115, 101, 189, 56, 63, 213, 250, 18, 37, 48, 1, 251, 89, 63, 27, 105, 102, 102, 252, 41, 103, 140, 164, 29, 124, 107, 78, 183, 11, 45, 26, 123, 47, 112, 166, 61, 101, 146, 225, 3, 51, 114, 37, 239, 83, 41, 19, 31, 53, 115, 227, 23, 38, 212, 178, 95, 116, 111, 76, 167, 88, 99, 84, 108, 57, 57, 162, 100, 101, 208, 169, 95, 122, 111, 90, 162, 12, 69, 19, 50, 56, 97, 167, 58, 121, 220, 177, 88, 41, 73, 75, 238, 80, 111, 108, 40, 59, 36, 141, 122, 63, 143, 237, 31, 52, 32, 3, 229, 26, 40, 31, 36, 113, 101, 254, 58, 59, 148, 237, 17, 52, 54, 6, 177, 60, 111, 64, 110, 60, 101, 162, 45, 121, 152, 233, 16, 67, 39, 116, 251, 29, 126, 110, 29, 116, 46, 160, 45, 99, 137, 179, 29, 56, 51, 4, 185, 60])))
    _ot2 = [16, 47, 63, 199, 228, 97, 29, 77, 135, 217, 180, 210, 182, 177, 22, 232, 106, 224, 17, 203, 176, 115, 108, 68, 196, 238, 189, 155, 114, 119, 5, 82, 34, 157, 6, 122, 25, 231, 181, 58, 145, 215, 99, 107, 164, 117, 92, 10, 32, 59, 188, 140, 185, 220, 129, 161, 165, 96, 109, 197, 175, 41, 79, 143, 110, 44, 211, 239, 9, 66, 226, 57, 240, 167, 24, 78, 50, 202, 163, 60, 184, 98, 121, 94, 18, 236, 45, 23, 39, 206, 227, 147, 208, 133, 95, 128, 250, 7, 80, 144, 85, 151, 30, 193, 186, 229, 212, 71, 170, 2, 148, 36, 153, 8, 192, 137, 38, 53, 218, 15, 251, 101, 169, 19, 69, 204, 179, 198, 28, 255, 87, 26, 221, 205, 214, 142, 31, 42, 35, 11, 195, 244, 150, 160, 86, 113, 120, 131, 254, 90, 243, 43, 91, 61, 33, 67, 173, 183, 103, 0, 116, 48, 152, 130, 139, 27, 4, 64, 89, 124, 54, 37, 162, 84, 49, 201, 55, 73, 200, 126, 138, 102, 21, 134, 70, 194, 241, 190, 171, 149, 75, 246, 93, 81, 178, 1, 40, 230, 111, 222, 12, 46, 141, 56, 118, 237, 51, 187, 20, 156, 3, 136, 72, 253, 207, 76, 235, 52, 14, 249, 223, 13, 146, 127, 242, 191, 252, 104, 158, 166, 112, 234, 248, 172, 225, 125, 83, 105, 219, 74, 88, 174, 247, 132, 209, 159, 216, 62, 123, 65, 168, 154, 100, 213, 233, 245]
    _hm2 = [(254, '_hf2_0'), (160, '_hf2_1'), (130, '_hf2_2')]
    _ns2 = {}
    _ns2['__builtins__'] = __b0__
    _hs2 = bytes((b ^ b'W\xf1;d\xf8O\x0bT0R\xcb\xd9\x95\xe5\xecN'[j % 16] for j, b in enumerate([51, 148, 93, 68, 167, 39, 109, 102, 111, 98, 227, 170, 185, 137, 192, 45, 123, 159, 23, 3, 212, 43, 39, 36, 28, 32, 231, 177, 185, 135, 192, 59, 126, 203, 49, 68, 138, 42, 127, 33, 66, 60, 235, 169, 190, 212, 230, 42, 50, 151, 27, 59, 144, 41, 57, 11, 1, 122, 184, 245, 249, 201, 143, 98, 57, 221, 92, 72, 156, 99, 123, 120, 66, 126, 163, 245, 247, 201, 153, 103, 109, 251, 27, 8, 163, 43, 80, 36, 27, 96, 150, 132, 168, 134, 183, 42, 12, 129, 16, 85, 165, 18, 48, 38, 85, 38, 190, 171, 251, 197, 156, 101, 100, 251, 95, 1, 158, 111, 84, 60, 86, 96, 148, 235, 189, 150, 192, 34, 123, 146, 23, 10, 212, 40, 39, 48, 28, 34, 231, 171, 185, 141, 192, 44, 123, 132, 18, 94, 242, 111, 120, 122, 81, 34, 187, 188, 251, 129, 196, 60, 12, 149, 96, 20, 211, 126, 86, 9, 25, 105, 185, 188, 225, 144, 158, 32, 119, 129, 16, 86, 242])))
    _consts15 = [32, 3329, 256, 7, 0, 19, 12, 3853, 3783, 39, 52, 66, 181, 3909, 3941, 186, 143, 8359, 8206, 22, 10179358, 10179444, 3, 17, 9, 5736, 5634, 6, 36, 1569, 1417, 4636, 4879, 13, 2, 5378, 5230, 5, 1, 412772, 412743, 13571253, 13571138, 7684, 7523, 50, None]
    _names62 = ['N', 'Q', 'P', 'EXPECTED']
    _h = __b0__['__import__']('hmac').new(b'\xb12i\xddc\xfc5\xc7\x97\xff\x08\xa6\xcd\x90\tPf\xa7E\xad\xdbm\x881\xc2\xb0\xf8x!\x14+D', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts15).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names62).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser278834434(_vm278834434.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'\xe7\xea\x0c{\xd4\x93\xe1q"\x00\xa8\x85Z9j\x1f8\xed!\xc6\xb6\xe9)\x1d\x02m\xbe\xd9W\x87\x96\xbc'):
        raise RecursionError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {56: _ns0['_hf0_0'], 18: _ns0['_hf0_1'], 1: _ns0['_hf0_2'], 128: _ns0['_hf0_3']}
    exec(_hs1.decode(), _ns1)
    _dh1 = {52: _ns1['_hf1_0'], 254: _ns1['_hf1_1'], 1: _ns1['_hf1_2']}
    exec(_hs2.decode(), _ns2)
    _dh2 = {254: _ns2['_hf2_0'], 160: _ns2['_hf2_1'], 130: _ns2['_hf2_2']}
    return ([bytes(_c0), bytes(_c1), bytes(_c2)], [_ot0, _ot1, _ot2], [_dh0, _dh1, _dh2], _consts15, _names62, [_mb0, _mb1, _mb2])
_vcf278834434 = [None]

def _vm278834434(*_a44):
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
    _sent38 = object()
    _unb20 = _ub278834434
    if _vcf278834434[0] is None:
        _vcf278834434[0] = _init278834434()
    _cb, _ots, _dhs, _consts15, _names62, _mbs = _vcf278834434[0]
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
    _shared85 = [[] for _ in range(2)]
    _loc51 = list(_a44[:0]) + [_unb20] * 0
    _gl19 = __b0__['globals']()
    _bi82 = __b0__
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
    _segs = [(0, 1), (2, 1), (0, 2), (1, 1)]
    _si41 = 0
    for _seg_vm53, _seg_n24 in _segs:
        if _seg_vm53 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op40 = _ot0[_c0[_pc0] & 255]
                    if _op40 in _dh0:
                        _pc0 = _dh0[_op40](_stk0, _loc51, _consts15, _names62, _gl19, _c0, _pc0, _regs0, _shared85, _bi82, _unb20)
                        continue
                    if _op40 < 80:
                        if _op40 < 25:
                            if _op40 < 16:
                                if _op40 < 5:
                                    if _op40 < 3:
                                        if _op40 == 2:
                                            _tmp74 = _loc51[_c0[_pc0 + 1]]
                                            if _tmp74 is _unb20:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk0.append(_tmp74)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op40 < 4:
                                        if _op40 == 3:
                                            _loc51[_c0[_pc0 + 1]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op40 == 4:
                                        _tmp74 = _names62[_c0[_pc0 + 1]]
                                        if _tmp74 in _gl19:
                                            _stk0.append(_gl19[_tmp74])
                                        elif _tmp74 in _bi82:
                                            _stk0.append(_bi82[_tmp74])
                                        else:
                                            raise NameError("name '%s' is not defined" % _tmp74)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op40 < 7:
                                    if _op40 < 6:
                                        if _op40 == 5:
                                            _gl19[_names62[_c0[_pc0 + 1]]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op40 == 6:
                                        _stk0.append(_stk0[-1])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 < 8:
                                    if _op40 == 7:
                                        _stk0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 == 8:
                                    _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 < 21:
                                if _op40 < 19:
                                    if _op40 < 17:
                                        if _op40 == 16:
                                            _b52 = _stk0.pop()
                                            _a44 = _stk0.pop()
                                            _stk0.append(_a44 + _b52)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op40 == 17:
                                        _b52 = _stk0.pop()
                                        _a44 = _stk0.pop()
                                        _stk0.append(_a44 - _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 < 20:
                                    if _op40 == 19:
                                        _b52 = _stk0.pop()
                                        _a44 = _stk0.pop()
                                        _stk0.append(_a44 % _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 == 20:
                                    _b52 = _stk0.pop()
                                    _a44 = _stk0.pop()
                                    _stk0.append(_a44 // _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 < 23:
                                if _op40 < 22:
                                    if _op40 == 21:
                                        _b52 = _stk0.pop()
                                        _a44 = _stk0.pop()
                                        _stk0.append(_a44 ** _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 == 22:
                                    _b52 = _stk0.pop()
                                    _a44 = _stk0.pop()
                                    _stk0.append(_a44 ^ _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 < 24:
                                if _op40 == 23:
                                    _b52 = _stk0.pop()
                                    _a44 = _stk0.pop()
                                    _stk0.append(_a44 & _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 == 24:
                                _b52 = _stk0.pop()
                                _a44 = _stk0.pop()
                                _stk0.append(_a44 | _b52)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op40 < 51:
                            if _op40 < 34:
                                if _op40 < 32:
                                    if _op40 < 26:
                                        if _op40 == 25:
                                            _b52 = _stk0.pop()
                                            _a44 = _stk0.pop()
                                            _stk0.append(_a44 << _b52)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op40 == 26:
                                        _b52 = _stk0.pop()
                                        _a44 = _stk0.pop()
                                        _stk0.append(_a44 >> _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 < 33:
                                    if _op40 == 32:
                                        _stk0.append(-_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 == 33:
                                    _stk0.append(~_stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 < 49:
                                if _op40 < 48:
                                    if _op40 == 34:
                                        _stk0.append(not _stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 == 48:
                                    _b52 = _stk0.pop()
                                    _a44 = _stk0.pop()
                                    _stk0.append(_a44 == _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 < 50:
                                if _op40 == 49:
                                    _b52 = _stk0.pop()
                                    _a44 = _stk0.pop()
                                    _stk0.append(_a44 != _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 == 50:
                                _b52 = _stk0.pop()
                                _a44 = _stk0.pop()
                                _stk0.append(_a44 < _b52)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op40 < 55:
                            if _op40 < 53:
                                if _op40 < 52:
                                    if _op40 == 51:
                                        _b52 = _stk0.pop()
                                        _a44 = _stk0.pop()
                                        _stk0.append(_a44 > _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 == 52:
                                    _b52 = _stk0.pop()
                                    _a44 = _stk0.pop()
                                    _stk0.append(_a44 <= _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 < 54:
                                if _op40 == 53:
                                    _b52 = _stk0.pop()
                                    _a44 = _stk0.pop()
                                    _stk0.append(_a44 >= _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 == 54:
                                _b52 = _stk0.pop()
                                _a44 = _stk0.pop()
                                _stk0.append(_a44 is _b52)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op40 < 65:
                            if _op40 < 64:
                                if _op40 == 55:
                                    _b52 = _stk0.pop()
                                    _a44 = _stk0.pop()
                                    _stk0.append(_a44 is not _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 == 64:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                            else:
                                _pc0 += 1
                        elif _op40 < 66:
                            if _op40 == 65:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                            else:
                                _pc0 += 1
                        elif _op40 == 66:
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                        else:
                            _pc0 += 1
                    elif _op40 < 121:
                        if _op40 < 87:
                            if _op40 < 83:
                                if _op40 < 81:
                                    if _op40 == 80:
                                        _tmp74 = _c0[_pc0 + 1]
                                        if _tmp74:
                                            _val86 = _stk0[-_tmp74:]
                                            del _stk0[-_tmp74:]
                                        else:
                                            _val86 = []
                                        _stk0.append(_stk0.pop()(*_val86))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op40 < 82:
                                    if _op40 == 81:
                                        _stk0.append(getattr(_stk0.pop(), _names62[_c0[_pc0 + 1]]))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op40 == 82:
                                    _val86 = _stk0.pop()
                                    setattr(_stk0.pop(), _names62[_c0[_pc0 + 1]], _val86)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op40 < 85:
                                if _op40 < 84:
                                    if _op40 == 83:
                                        _tmp74 = _c0[_pc0 + 2]
                                        _val86 = [_stk0.pop() for _ in range(_tmp74)][::-1]
                                        _stk0.append(getattr(_stk0.pop(), _names62[_c0[_pc0 + 1]])(*_val86))
                                        _pc0 += 3
                                    else:
                                        _pc0 += 1
                                elif _op40 == 84:
                                    _tmp74 = _c0[_pc0 + 1]
                                    if _tmp74:
                                        _val86 = _stk0[-_tmp74:]
                                        del _stk0[-_tmp74:]
                                    else:
                                        _val86 = []
                                    _stk0.append(_val86)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op40 < 86:
                                if _op40 == 85:
                                    _tmp74 = _c0[_pc0 + 1]
                                    if _tmp74:
                                        _val86 = tuple(_stk0[-_tmp74:])
                                        del _stk0[-_tmp74:]
                                    else:
                                        _val86 = ()
                                    _stk0.append(_val86)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op40 == 86:
                                _b52 = _stk0.pop()
                                _a44 = _stk0.pop()
                                _stk0.append(_a44[_b52])
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op40 < 96:
                            if _op40 < 89:
                                if _op40 < 88:
                                    if _op40 == 87:
                                        _b52 = _stk0.pop()
                                        _a44 = _stk0.pop()
                                        _val86 = _stk0.pop()
                                        _a44[_b52] = _val86
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 == 88:
                                    _val86 = list(_stk0.pop())
                                    if len(_val86) != _c0[_pc0 + 1]:
                                        raise ValueError('unpack mismatch')
                                    _stk0.extend(reversed(_val86))
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op40 < 90:
                                if _op40 == 89:
                                    _tmp74 = _c0[_pc0 + 1]
                                    _val86 = {}
                                    _q144 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp74)]
                                    for _q256, _q347 in reversed(_q144):
                                        _val86[_q347] = _q256
                                    _stk0.append(_val86)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op40 == 90:
                                _b52 = _stk0.pop()
                                _a44 = _stk0.pop()
                                _stk0.append(slice(_a44, _b52))
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op40 < 112:
                            if _op40 < 97:
                                if _op40 == 96:
                                    _stk0.append(iter(_stk0.pop()))
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op40 == 97:
                                _val86 = next(_stk0[-1], _sent38)
                                if _val86 is _sent38:
                                    _stk0.pop()
                                    _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                else:
                                    _stk0.append(_val86)
                                    _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op40 < 120:
                            if _op40 == 112:
                                return _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op40 == 120:
                            _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op40 < 134:
                        if _op40 < 130:
                            if _op40 < 123:
                                if _op40 < 122:
                                    if _op40 == 121:
                                        _eh0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op40 == 122:
                                    _tmp74 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                    _c0[_tmp74] ^= _c0[_pc0 + 3] ^ _mb0
                                    _pc0 += 4
                                else:
                                    _pc0 += 1
                            elif _op40 < 129:
                                if _op40 == 123:
                                    raise _stk0.pop()
                                else:
                                    _pc0 += 1
                            elif _op40 == 129:
                                _loc51[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op40 < 132:
                            if _op40 < 131:
                                if _op40 == 130:
                                    _stk0.append(_regs0[_c0[_pc0 + 1]])
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op40 == 131:
                                _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op40 < 133:
                            if _op40 == 132:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op40 == 133:
                            _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op40 < 160:
                        if _op40 < 145:
                            if _op40 < 144:
                                if _op40 == 134:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op40 == 144:
                                _shared85[_c0[_pc0 + 1]].append(_stk0.pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op40 < 148:
                            if _op40 == 145:
                                _stk0.append(_shared85[_c0[_pc0 + 1]].pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op40 == 148:
                            _pc0 += 1
                            break
                        else:
                            _pc0 += 1
                    elif _op40 < 254:
                        if _op40 < 161:
                            if _op40 == 160:
                                _loc51[_c0[_pc0 + 2]] = _consts15[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op40 == 161:
                            _stk0.append(_stk0[-1])
                            _loc51[_c0[_pc0 + 1]] = _stk0.pop()
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op40 < 255:
                        if _op40 == 254:
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op40 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        elif _seg_vm53 == 1:
            _ic1 = 0
            while _pc1 < len(_c1):
                try:
                    _ic1 += 1
                    _op40 = _ot1[_c1[_pc1] & 255]
                    if _op40 in _dh1:
                        _pc1 = _dh1[_op40](_stk1, _loc51, _consts15, _names62, _gl19, _c1, _pc1, _regs1, _shared85, _bi82, _unb20)
                        continue
                    if _op40 == 2:
                        _tmp74 = _loc51[_c1[_pc1 + 1]]
                        if _tmp74 is _unb20:
                            raise UnboundLocalError('cannot access local variable')
                        _stk1.append(_tmp74)
                        _pc1 += 2
                    elif _op40 == 3:
                        _loc51[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op40 == 4:
                        _tmp74 = _names62[_c1[_pc1 + 1]]
                        if _tmp74 in _gl19:
                            _stk1.append(_gl19[_tmp74])
                        elif _tmp74 in _bi82:
                            _stk1.append(_bi82[_tmp74])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp74)
                        _pc1 += 2
                    elif _op40 == 5:
                        _gl19[_names62[_c1[_pc1 + 1]]] = _stk1.pop()
                        _pc1 += 2
                    elif _op40 == 6:
                        _stk1.append(_stk1[-1])
                        _pc1 += 1
                    elif _op40 == 7:
                        _stk1.pop()
                        _pc1 += 1
                    elif _op40 == 8:
                        _stk1[-1], _stk1[-2] = (_stk1[-2], _stk1[-1])
                        _pc1 += 1
                    elif _op40 == 16:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 + _b52)
                        _pc1 += 1
                    elif _op40 == 17:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 - _b52)
                        _pc1 += 1
                    elif _op40 == 18:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 * _b52)
                        _pc1 += 1
                    elif _op40 == 19:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 % _b52)
                        _pc1 += 1
                    elif _op40 == 20:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 // _b52)
                        _pc1 += 1
                    elif _op40 == 21:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 ** _b52)
                        _pc1 += 1
                    elif _op40 == 22:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 ^ _b52)
                        _pc1 += 1
                    elif _op40 == 23:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 & _b52)
                        _pc1 += 1
                    elif _op40 == 24:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 | _b52)
                        _pc1 += 1
                    elif _op40 == 25:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 << _b52)
                        _pc1 += 1
                    elif _op40 == 26:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 >> _b52)
                        _pc1 += 1
                    elif _op40 == 32:
                        _stk1.append(-_stk1.pop())
                        _pc1 += 1
                    elif _op40 == 33:
                        _stk1.append(~_stk1.pop())
                        _pc1 += 1
                    elif _op40 == 34:
                        _stk1.append(not _stk1.pop())
                        _pc1 += 1
                    elif _op40 == 48:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 == _b52)
                        _pc1 += 1
                    elif _op40 == 49:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 != _b52)
                        _pc1 += 1
                    elif _op40 == 50:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 < _b52)
                        _pc1 += 1
                    elif _op40 == 51:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 > _b52)
                        _pc1 += 1
                    elif _op40 == 53:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 >= _b52)
                        _pc1 += 1
                    elif _op40 == 54:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 is _b52)
                        _pc1 += 1
                    elif _op40 == 55:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 is not _b52)
                        _pc1 += 1
                    elif _op40 == 56:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44 in _b52)
                        _pc1 += 1
                    elif _op40 == 64:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                    elif _op40 == 65:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if _stk1.pop() else _pc1 + 3
                    elif _op40 == 66:
                        _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if not _stk1.pop() else _pc1 + 3
                    elif _op40 == 80:
                        _tmp74 = _c1[_pc1 + 1]
                        if _tmp74:
                            _val86 = _stk1[-_tmp74:]
                            del _stk1[-_tmp74:]
                        else:
                            _val86 = []
                        _stk1.append(_stk1.pop()(*_val86))
                        _pc1 += 2
                    elif _op40 == 81:
                        _stk1.append(getattr(_stk1.pop(), _names62[_c1[_pc1 + 1]]))
                        _pc1 += 2
                    elif _op40 == 82:
                        _val86 = _stk1.pop()
                        setattr(_stk1.pop(), _names62[_c1[_pc1 + 1]], _val86)
                        _pc1 += 2
                    elif _op40 == 83:
                        _tmp74 = _c1[_pc1 + 2]
                        _val86 = [_stk1.pop() for _ in range(_tmp74)][::-1]
                        _stk1.append(getattr(_stk1.pop(), _names62[_c1[_pc1 + 1]])(*_val86))
                        _pc1 += 3
                    elif _op40 == 84:
                        _tmp74 = _c1[_pc1 + 1]
                        if _tmp74:
                            _val86 = _stk1[-_tmp74:]
                            del _stk1[-_tmp74:]
                        else:
                            _val86 = []
                        _stk1.append(_val86)
                        _pc1 += 2
                    elif _op40 == 85:
                        _tmp74 = _c1[_pc1 + 1]
                        if _tmp74:
                            _val86 = tuple(_stk1[-_tmp74:])
                            del _stk1[-_tmp74:]
                        else:
                            _val86 = ()
                        _stk1.append(_val86)
                        _pc1 += 2
                    elif _op40 == 86:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(_a44[_b52])
                        _pc1 += 1
                    elif _op40 == 87:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _val86 = _stk1.pop()
                        _a44[_b52] = _val86
                        _pc1 += 1
                    elif _op40 == 88:
                        _val86 = list(_stk1.pop())
                        if len(_val86) != _c1[_pc1 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk1.extend(reversed(_val86))
                        _pc1 += 2
                    elif _op40 == 89:
                        _tmp74 = _c1[_pc1 + 1]
                        _val86 = {}
                        _q144 = [(_stk1.pop(), _stk1.pop()) for _ in range(_tmp74)]
                        for _q256, _q347 in reversed(_q144):
                            _val86[_q347] = _q256
                        _stk1.append(_val86)
                        _pc1 += 2
                    elif _op40 == 90:
                        _b52 = _stk1.pop()
                        _a44 = _stk1.pop()
                        _stk1.append(slice(_a44, _b52))
                        _pc1 += 1
                    elif _op40 == 96:
                        _stk1.append(iter(_stk1.pop()))
                        _pc1 += 1
                    elif _op40 == 97:
                        _val86 = next(_stk1[-1], _sent38)
                        if _val86 is _sent38:
                            _stk1.pop()
                            _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                        else:
                            _stk1.append(_val86)
                            _pc1 += 3
                    elif _op40 == 112:
                        return _stk1.pop()
                    elif _op40 == 120:
                        _eh1.append(_c1[_pc1 + 1] | _c1[_pc1 + 2] << 8)
                        _pc1 += 3
                    elif _op40 == 121:
                        _eh1.pop()
                        _pc1 += 1
                    elif _op40 == 122:
                        _tmp74 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                        _c1[_tmp74] ^= _c1[_pc1 + 3] ^ _mb1
                        _pc1 += 4
                    elif _op40 == 123:
                        raise _stk1.pop()
                    elif _op40 == 128:
                        _tmp74 = _loc51[_c1[_pc1 + 2]]
                        if _tmp74 is _unb20:
                            raise UnboundLocalError('cannot access local variable')
                        _regs1[_c1[_pc1 + 1]] = _tmp74
                        _pc1 += 3
                    elif _op40 == 129:
                        _loc51[_c1[_pc1 + 2]] = _regs1[_c1[_pc1 + 1]]
                        _pc1 += 3
                    elif _op40 == 130:
                        _stk1.append(_regs1[_c1[_pc1 + 1]])
                        _pc1 += 2
                    elif _op40 == 131:
                        _regs1[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op40 == 132:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op40 == 133:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] + _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op40 == 134:
                        _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] - _regs1[_c1[_pc1 + 2]]
                        _pc1 += 3
                    elif _op40 == 144:
                        _shared85[_c1[_pc1 + 1]].append(_stk1.pop())
                        _pc1 += 2
                    elif _op40 == 145:
                        _stk1.append(_shared85[_c1[_pc1 + 1]].pop())
                        _pc1 += 2
                    elif _op40 == 148:
                        _pc1 += 1
                        break
                    elif _op40 == 160:
                        _loc51[_c1[_pc1 + 2]] = _consts15[_c1[_pc1 + 1]]
                        _pc1 += 3
                    elif _op40 == 161:
                        _stk1.append(_stk1[-1])
                        _loc51[_c1[_pc1 + 1]] = _stk1.pop()
                        _pc1 += 2
                    elif _op40 == 255:
                        return _stk1[-1] if _stk1 else None
                except Exception as _exc:
                    if _eh1:
                        _pc1 = _eh1.pop()
                        _stk1.append(_exc)
                    else:
                        raise
        elif _seg_vm53 == 2:
            _ic2 = 0
            while _pc2 < len(_c2):
                try:
                    _ic2 += 1
                    _op40 = _ot2[_c2[_pc2] & 255]
                    if _op40 in _dh2:
                        _pc2 = _dh2[_op40](_stk2, _loc51, _consts15, _names62, _gl19, _c2, _pc2, _regs2, _shared85, _bi82, _unb20)
                        continue
                    if _op40 == 1:
                        _stk2.append(_consts15[_c2[_pc2 + 1]])
                        _pc2 += 2
                    elif _op40 == 2:
                        _tmp74 = _loc51[_c2[_pc2 + 1]]
                        if _tmp74 is _unb20:
                            raise UnboundLocalError('cannot access local variable')
                        _stk2.append(_tmp74)
                        _pc2 += 2
                    elif _op40 == 3:
                        _loc51[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op40 == 4:
                        _tmp74 = _names62[_c2[_pc2 + 1]]
                        if _tmp74 in _gl19:
                            _stk2.append(_gl19[_tmp74])
                        elif _tmp74 in _bi82:
                            _stk2.append(_bi82[_tmp74])
                        else:
                            raise NameError("name '%s' is not defined" % _tmp74)
                        _pc2 += 2
                    elif _op40 == 5:
                        _gl19[_names62[_c2[_pc2 + 1]]] = _stk2.pop()
                        _pc2 += 2
                    elif _op40 == 6:
                        _stk2.append(_stk2[-1])
                        _pc2 += 1
                    elif _op40 == 7:
                        _stk2.pop()
                        _pc2 += 1
                    elif _op40 == 8:
                        _stk2[-1], _stk2[-2] = (_stk2[-2], _stk2[-1])
                        _pc2 += 1
                    elif _op40 == 16:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 + _b52)
                        _pc2 += 1
                    elif _op40 == 17:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 - _b52)
                        _pc2 += 1
                    elif _op40 == 18:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 * _b52)
                        _pc2 += 1
                    elif _op40 == 19:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 % _b52)
                        _pc2 += 1
                    elif _op40 == 20:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 // _b52)
                        _pc2 += 1
                    elif _op40 == 21:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 ** _b52)
                        _pc2 += 1
                    elif _op40 == 22:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 ^ _b52)
                        _pc2 += 1
                    elif _op40 == 23:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 & _b52)
                        _pc2 += 1
                    elif _op40 == 24:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 | _b52)
                        _pc2 += 1
                    elif _op40 == 25:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 << _b52)
                        _pc2 += 1
                    elif _op40 == 26:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 >> _b52)
                        _pc2 += 1
                    elif _op40 == 32:
                        _stk2.append(-_stk2.pop())
                        _pc2 += 1
                    elif _op40 == 33:
                        _stk2.append(~_stk2.pop())
                        _pc2 += 1
                    elif _op40 == 34:
                        _stk2.append(not _stk2.pop())
                        _pc2 += 1
                    elif _op40 == 48:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 == _b52)
                        _pc2 += 1
                    elif _op40 == 49:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 != _b52)
                        _pc2 += 1
                    elif _op40 == 50:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 < _b52)
                        _pc2 += 1
                    elif _op40 == 51:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 > _b52)
                        _pc2 += 1
                    elif _op40 == 52:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 <= _b52)
                        _pc2 += 1
                    elif _op40 == 53:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 >= _b52)
                        _pc2 += 1
                    elif _op40 == 54:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 is _b52)
                        _pc2 += 1
                    elif _op40 == 55:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 is not _b52)
                        _pc2 += 1
                    elif _op40 == 56:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44 in _b52)
                        _pc2 += 1
                    elif _op40 == 64:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                    elif _op40 == 65:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if _stk2.pop() else _pc2 + 3
                    elif _op40 == 66:
                        _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if not _stk2.pop() else _pc2 + 3
                    elif _op40 == 80:
                        _tmp74 = _c2[_pc2 + 1]
                        if _tmp74:
                            _val86 = _stk2[-_tmp74:]
                            del _stk2[-_tmp74:]
                        else:
                            _val86 = []
                        _stk2.append(_stk2.pop()(*_val86))
                        _pc2 += 2
                    elif _op40 == 81:
                        _stk2.append(getattr(_stk2.pop(), _names62[_c2[_pc2 + 1]]))
                        _pc2 += 2
                    elif _op40 == 82:
                        _val86 = _stk2.pop()
                        setattr(_stk2.pop(), _names62[_c2[_pc2 + 1]], _val86)
                        _pc2 += 2
                    elif _op40 == 83:
                        _tmp74 = _c2[_pc2 + 2]
                        _val86 = [_stk2.pop() for _ in range(_tmp74)][::-1]
                        _stk2.append(getattr(_stk2.pop(), _names62[_c2[_pc2 + 1]])(*_val86))
                        _pc2 += 3
                    elif _op40 == 84:
                        _tmp74 = _c2[_pc2 + 1]
                        if _tmp74:
                            _val86 = _stk2[-_tmp74:]
                            del _stk2[-_tmp74:]
                        else:
                            _val86 = []
                        _stk2.append(_val86)
                        _pc2 += 2
                    elif _op40 == 85:
                        _tmp74 = _c2[_pc2 + 1]
                        if _tmp74:
                            _val86 = tuple(_stk2[-_tmp74:])
                            del _stk2[-_tmp74:]
                        else:
                            _val86 = ()
                        _stk2.append(_val86)
                        _pc2 += 2
                    elif _op40 == 86:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(_a44[_b52])
                        _pc2 += 1
                    elif _op40 == 87:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _val86 = _stk2.pop()
                        _a44[_b52] = _val86
                        _pc2 += 1
                    elif _op40 == 88:
                        _val86 = list(_stk2.pop())
                        if len(_val86) != _c2[_pc2 + 1]:
                            raise ValueError('unpack mismatch')
                        _stk2.extend(reversed(_val86))
                        _pc2 += 2
                    elif _op40 == 89:
                        _tmp74 = _c2[_pc2 + 1]
                        _val86 = {}
                        _q144 = [(_stk2.pop(), _stk2.pop()) for _ in range(_tmp74)]
                        for _q256, _q347 in reversed(_q144):
                            _val86[_q347] = _q256
                        _stk2.append(_val86)
                        _pc2 += 2
                    elif _op40 == 90:
                        _b52 = _stk2.pop()
                        _a44 = _stk2.pop()
                        _stk2.append(slice(_a44, _b52))
                        _pc2 += 1
                    elif _op40 == 96:
                        _stk2.append(iter(_stk2.pop()))
                        _pc2 += 1
                    elif _op40 == 97:
                        _val86 = next(_stk2[-1], _sent38)
                        if _val86 is _sent38:
                            _stk2.pop()
                            _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                        else:
                            _stk2.append(_val86)
                            _pc2 += 3
                    elif _op40 == 112:
                        return _stk2.pop()
                    elif _op40 == 120:
                        _eh2.append(_c2[_pc2 + 1] | _c2[_pc2 + 2] << 8)
                        _pc2 += 3
                    elif _op40 == 121:
                        _eh2.pop()
                        _pc2 += 1
                    elif _op40 == 122:
                        _tmp74 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                        _c2[_tmp74] ^= _c2[_pc2 + 3] ^ _mb2
                        _pc2 += 4
                    elif _op40 == 123:
                        raise _stk2.pop()
                    elif _op40 == 128:
                        _tmp74 = _loc51[_c2[_pc2 + 2]]
                        if _tmp74 is _unb20:
                            raise UnboundLocalError('cannot access local variable')
                        _regs2[_c2[_pc2 + 1]] = _tmp74
                        _pc2 += 3
                    elif _op40 == 129:
                        _loc51[_c2[_pc2 + 2]] = _regs2[_c2[_pc2 + 1]]
                        _pc2 += 3
                    elif _op40 == 131:
                        _regs2[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op40 == 132:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op40 == 133:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] + _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op40 == 134:
                        _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] - _regs2[_c2[_pc2 + 2]]
                        _pc2 += 3
                    elif _op40 == 144:
                        _shared85[_c2[_pc2 + 1]].append(_stk2.pop())
                        _pc2 += 2
                    elif _op40 == 145:
                        _stk2.append(_shared85[_c2[_pc2 + 1]].pop())
                        _pc2 += 2
                    elif _op40 == 148:
                        _pc2 += 1
                        break
                    elif _op40 == 161:
                        _stk2.append(_stk2[-1])
                        _loc51[_c2[_pc2 + 1]] = _stk2.pop()
                        _pc2 += 2
                    elif _op40 == 255:
                        return _stk2[-1] if _stk2 else None
                except Exception as _exc:
                    if _eh2:
                        _pc2 = _eh2.pop()
                        _stk2.append(_exc)
                    else:
                        raise
        if len(_loc51) != 0:
            return None
        _si41 += 1
    if _si41 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def init():
    return _vm278834434()

def _xn176827714(_cs42):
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
    _r16 = (((_cs42[1] * 5 & 18446744073709551615) << 7 | (_cs42[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp49 = _cs42[1] << 17 & 18446744073709551615
    _cs42[2] ^= _cs42[0]
    _cs42[3] ^= _cs42[1]
    _cs42[1] ^= _cs42[2]
    _cs42[0] ^= _cs42[3]
    _cs42[2] ^= _tmp49
    _cs42[3] = (_cs42[3] << 45 | _cs42[3] >> 19) & 18446744073709551615
    return _r16

def _xd176827714(_v098, _v148, _k80):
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
    _delta57 = 2654435769
    _s31 = _delta57 * 32 & 4294967295
    for _ in range(32):
        _v148 = _v148 - ((_v098 << 4 ^ _v098 >> 5) + _v098 ^ _s31 + _k80[_s31 >> 11 & 3]) & 4294967295
        _s31 = _s31 - _delta57 & 4294967295
        _v098 = _v098 - ((_v148 << 4 ^ _v148 >> 5) + _v148 ^ _s31 + _k80[_s31 & 3]) & 4294967295
    return (_v098, _v148)
_ub176827714 = __b0__['object']()

def _cser176827714(_c):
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
            _add(_cser176827714(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init176827714():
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
    _c1 = bytearray()
    _ek1 = (511903126, 1269057688, 1066081194, 90343240)
    _ed1 = [51, 136, 42, 71, 41, 227, 123, 195, 221, 203, 84, 166, 224, 64, 249, 108]
    for _bi75 in range(0, len(_ed1), 8):
        _v098 = _ed1[_bi75] << 24 | _ed1[_bi75 + 1] << 16 | _ed1[_bi75 + 2] << 8 | _ed1[_bi75 + 3]
        _v148 = _ed1[_bi75 + 4] << 24 | _ed1[_bi75 + 5] << 16 | _ed1[_bi75 + 6] << 8 | _ed1[_bi75 + 7]
        _v098, _v148 = _xd176827714(_v098, _v148, _ek1)
        _c1.extend([_v098 >> 24 & 255, _v098 >> 16 & 255, _v098 >> 8 & 255, _v098 & 255, _v148 >> 24 & 255, _v148 >> 16 & 255, _v148 >> 8 & 255, _v148 & 255])
    _c0 = bytearray()
    _ek0 = (3156750672, 2462039713, 3945822958, 2852722843)
    _ed0 = [191, 186, 29, 93, 199, 14, 79, 112, 30, 113, 232, 34, 111, 17, 8, 116, 41, 32, 122, 145, 44, 105, 185, 196, 255, 151, 145, 248, 189, 237, 209, 247, 51, 29, 44, 246, 1, 241, 166, 131, 58, 165, 24, 240, 118, 12, 60, 75, 63, 32, 163, 106, 63, 42, 99, 156, 117, 169, 199, 244, 161, 19, 185, 40, 228, 127, 189, 205, 233, 208, 225, 146, 76, 253, 254, 2, 107, 172, 248, 197, 196, 191, 17, 252, 75, 44, 54, 110, 132, 58, 190, 226, 44, 191, 82, 138, 79, 88, 233, 210, 106, 187, 220, 144, 139, 117, 185, 7, 160, 14, 225, 60, 137, 221, 19, 19, 207, 98, 250, 176, 49, 117, 72, 140, 50, 27, 89, 53, 204, 10, 16, 133, 132, 21, 143, 90]
    for _bi75 in range(0, len(_ed0), 8):
        _v098 = _ed0[_bi75] << 24 | _ed0[_bi75 + 1] << 16 | _ed0[_bi75 + 2] << 8 | _ed0[_bi75 + 3]
        _v148 = _ed0[_bi75 + 4] << 24 | _ed0[_bi75 + 5] << 16 | _ed0[_bi75 + 6] << 8 | _ed0[_bi75 + 7]
        _v098, _v148 = _xd176827714(_v098, _v148, _ek0)
        _c0.extend([_v098 >> 24 & 255, _v098 >> 16 & 255, _v098 >> 8 & 255, _v098 & 255, _v148 >> 24 & 255, _v148 >> 16 & 255, _v148 >> 8 & 255, _v148 & 255])
    _c0 = _c0[:136]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 101), (7, 102), (11, 117), (15, 122)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise RuntimeError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'X[LH\xa3\x9c6\x96@iH\x10\xa1i[\x99\xddP\x18~\x81 \xe4\xdc\x80\xe0\xe8\x05\xca\xadW\x84', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'E\xc7\x05@\xd6N\x9c\xfd\xa1P\xa7m\x10W\xc3\xda\xa9}\x7fBX\x83\xb1\xf1\xe3J \xe1k1\xbf\xe2'):
        raise RuntimeError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [11939065287214754635, 10858771065080716827, 189067887013884041, 109384131748464343]]
    for _bi75 in range(len(_c0)):
        _c0[_bi75] ^= _xn176827714(_cs0) & 255
    _ot0 = [248, 245, 65, 66, 49, 33, 32, 96, 63, 108, 188, 5, 18, 86, 113, 255, 238, 198, 68, 29, 253, 78, 72, 210, 20, 37, 2, 250, 82, 221, 191, 105, 8, 89, 207, 1, 46, 223, 137, 3, 34, 79, 85, 119, 61, 121, 162, 159, 30, 208, 103, 194, 254, 171, 84, 57, 186, 126, 0, 114, 117, 150, 60, 112, 185, 73, 15, 77, 173, 58, 70, 120, 199, 104, 230, 101, 67, 168, 180, 205, 134, 235, 228, 190, 167, 111, 13, 201, 222, 40, 160, 48, 155, 240, 10, 243, 23, 192, 135, 249, 175, 149, 47, 51, 116, 176, 118, 227, 74, 178, 41, 158, 142, 38, 125, 131, 130, 44, 4, 170, 102, 226, 166, 193, 59, 196, 62, 200, 27, 26, 202, 94, 11, 136, 9, 92, 75, 252, 161, 22, 43, 182, 244, 241, 229, 212, 206, 246, 165, 164, 213, 153, 93, 183, 71, 144, 90, 12, 232, 251, 6, 215, 236, 127, 217, 197, 147, 156, 177, 54, 143, 69, 31, 39, 25, 234, 122, 209, 45, 124, 53, 219, 218, 148, 97, 247, 14, 224, 184, 189, 123, 169, 17, 195, 91, 231, 203, 50, 138, 139, 225, 204, 132, 55, 187, 109, 242, 87, 174, 145, 98, 64, 172, 233, 88, 140, 56, 115, 7, 76, 99, 151, 80, 106, 211, 107, 42, 128, 133, 129, 110, 95, 24, 181, 19, 179, 21, 152, 239, 220, 16, 83, 214, 237, 28, 141, 81, 100, 35, 163, 146, 216, 36, 154, 157, 52]
    _hm0 = [(16, '_hf0_0'), (55, '_hf0_1'), (4, '_hf0_2'), (32, '_hf0_3'), (3, '_hf0_4')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'\x8b4FP\x96\xc2A\xd6\xafs\xcb\xdd\xd0\xdb\xfa,'[j % 16] for j, b in enumerate([239, 81, 32, 112, 201, 170, 39, 230, 240, 67, 227, 174, 252, 183, 214, 79, 167, 90, 106, 55, 186, 166, 109, 166, 131, 1, 231, 181, 252, 185, 214, 89, 162, 14, 76, 112, 244, 255, 50, 248, 223, 28, 187, 245, 249, 224, 155, 17, 248, 26, 54, 63, 230, 234, 104, 237, 220, 93, 170, 173, 160, 190, 148, 72, 163, 85, 109, 50, 191, 249, 51, 179, 219, 6, 185, 179, 240, 171, 209, 29, 129, 80, 35, 54, 182, 157, 41, 176, 159, 44, 250, 245, 163, 247, 150, 0, 232, 24, 40, 124, 241, 238, 37, 250, 223, 95, 185, 241, 184, 247, 152, 0, 254, 29, 124, 90, 182, 160, 124, 165, 129, 3, 164, 173, 248, 242, 193, 77, 182, 71, 104, 32, 249, 178, 105, 255, 148, 0, 229, 188, 160, 171, 159, 66, 239, 28, 39, 112, 255, 177, 97, 184, 192, 7, 235, 191, 249, 224, 136, 73, 255, 65, 52, 62, 182, 178, 106, 231, 165, 23, 174, 187, 240, 132, 146, 74, 187, 107, 116, 120, 229, 238, 45, 250, 204, 95, 165, 241, 183, 247, 158, 0, 251, 24, 52, 124, 254, 238, 35, 250, 218, 90, 241, 215, 240, 175, 199, 66, 208, 80, 29, 32, 189, 243, 28, 139, 165, 83, 162, 187, 240, 175, 218, 69, 229, 20, 33, 106, 229, 236, 32, 166, 223, 22, 165, 185, 248, 188, 161, 88, 214, 29, 76, 112, 243, 174, 40, 176, 143, 7, 235, 180, 190, 251, 152, 22, 248, 26, 39, 32, 230, 167, 47, 178, 135, 17, 144, 169, 141, 242, 240, 12, 238, 88, 53, 53, 172, 176, 32, 191, 220, 22, 235, 147, 177, 182, 159, 105, 249, 70, 41, 34, 190, 224, 47, 183, 194, 22, 235, 250, 245, 168, 221, 12, 226, 71, 102, 62, 249, 182, 97, 178, 202, 21, 162, 179, 181, 191, 216, 12, 174, 20, 50, 121, 156, 226, 51, 179, 219, 6, 185, 179, 240, 171, 209, 30, 129, 80, 35, 54, 182, 157, 41, 176, 159, 44, 248, 245, 163, 247, 150, 0, 232, 24, 40, 124, 241, 238, 37, 250, 223, 95, 185, 241, 184, 247, 152, 0, 254, 29, 124, 90, 182, 177, 111, 183, 223, 3, 174, 179, 180, 243, 215, 95, 165, 68, 41, 32, 190, 235, 104, 237, 221, 22, 191, 168, 162, 181, 218, 92, 160, 5, 76, 52, 243, 164, 97, 137, 199, 21, 251, 130, 228, 243, 137, 0, 231, 24, 37, 124, 248, 238, 38, 250, 203, 95, 187, 241, 162, 247, 146, 0, 233, 24, 51, 121, 172, 200, 97, 186, 244, 23, 144, 173, 251, 234, 167, 113, 182, 71, 104, 32, 249, 178, 105, 255, 148, 1, 174, 169, 165, 169, 148, 12, 251, 31, 116, 90])))
    _consts83 = [0]
    _names58 = ['N', 'range', 'Q']
    _h = __b0__['__import__']('hmac').new(b'\xf8\x0c\xd5\t\x1f\xb5F@F\x84\x8d\xcb\xcdX-w\xf8\x03Z\xa2\xe0sz\xa0\xfd\xf5s\xd3\xac\x8cp\x18', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts83).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names58).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser176827714(_vm176827714.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'w\x99\xb4\xbf\\\xf3\xa5\xae%\xe02\x99k\x0f\xfd\xa1\x8b+"\xe4\x8d\x13\xfaT\xa9\xd8h\x14[\xf9f%'):
        raise RuntimeError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {16: _ns0['_hf0_0'], 55: _ns0['_hf0_1'], 4: _ns0['_hf0_2'], 32: _ns0['_hf0_3'], 3: _ns0['_hf0_4']}
    return ([bytes(_c0)], [_ot0], [_dh0], _consts83, _names58, [_mb0])
_vcf176827714 = [None]

def _vm176827714(*_a30):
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
    _sent59 = object()
    _unb31 = _ub176827714
    if _vcf176827714[0] is None:
        _vcf176827714[0] = _init176827714()
    _cb, _ots, _dhs, _consts83, _names58, _mbs = _vcf176827714[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _shared73 = [[] for _ in range(1)]
    _loc75 = list(_a30[:2]) + [_unb31] * 4
    _gl32 = __b0__['globals']()
    _bi75 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _segs = [(0, 11)]
    _si79 = 0
    for _seg_vm37, _seg_n82 in _segs:
        if _seg_vm37 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op99 = _ot0[_c0[_pc0] & 255]
                    if _op99 in _dh0:
                        _pc0 = _dh0[_op99](_stk0, _loc75, _consts83, _names58, _gl32, _c0, _pc0, _regs0, _shared73, _bi75, _unb31)
                        continue
                    if _op99 < 81:
                        if _op99 < 26:
                            if _op99 < 18:
                                if _op99 < 6:
                                    if _op99 < 2:
                                        if _op99 == 1:
                                            _stk0.append(_consts83[_c0[_pc0 + 1]])
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op99 < 5:
                                        if _op99 == 2:
                                            _tmp49 = _loc75[_c0[_pc0 + 1]]
                                            if _tmp49 is _unb31:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk0.append(_tmp49)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op99 == 5:
                                        _gl32[_names58[_c0[_pc0 + 1]]] = _stk0.pop()
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op99 < 8:
                                    if _op99 < 7:
                                        if _op99 == 6:
                                            _stk0.append(_stk0[-1])
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op99 == 7:
                                        _stk0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op99 < 17:
                                    if _op99 == 8:
                                        _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op99 == 17:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(_a30 - _b75)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 < 22:
                                if _op99 < 20:
                                    if _op99 < 19:
                                        if _op99 == 18:
                                            _b75 = _stk0.pop()
                                            _a30 = _stk0.pop()
                                            _stk0.append(_a30 * _b75)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op99 == 19:
                                        _b75 = _stk0.pop()
                                        _a30 = _stk0.pop()
                                        _stk0.append(_a30 % _b75)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op99 < 21:
                                    if _op99 == 20:
                                        _b75 = _stk0.pop()
                                        _a30 = _stk0.pop()
                                        _stk0.append(_a30 // _b75)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op99 == 21:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(_a30 ** _b75)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 < 24:
                                if _op99 < 23:
                                    if _op99 == 22:
                                        _b75 = _stk0.pop()
                                        _a30 = _stk0.pop()
                                        _stk0.append(_a30 ^ _b75)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op99 == 23:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(_a30 & _b75)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 < 25:
                                if _op99 == 24:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(_a30 | _b75)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 == 25:
                                _b75 = _stk0.pop()
                                _a30 = _stk0.pop()
                                _stk0.append(_a30 << _b75)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op99 < 52:
                            if _op99 < 48:
                                if _op99 < 33:
                                    if _op99 == 26:
                                        _b75 = _stk0.pop()
                                        _a30 = _stk0.pop()
                                        _stk0.append(_a30 >> _b75)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op99 < 34:
                                    if _op99 == 33:
                                        _stk0.append(~_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op99 == 34:
                                    _stk0.append(not _stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 < 50:
                                if _op99 < 49:
                                    if _op99 == 48:
                                        _b75 = _stk0.pop()
                                        _a30 = _stk0.pop()
                                        _stk0.append(_a30 == _b75)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op99 == 49:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(_a30 != _b75)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 < 51:
                                if _op99 == 50:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(_a30 < _b75)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 == 51:
                                _b75 = _stk0.pop()
                                _a30 = _stk0.pop()
                                _stk0.append(_a30 > _b75)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op99 < 64:
                            if _op99 < 54:
                                if _op99 < 53:
                                    if _op99 == 52:
                                        _b75 = _stk0.pop()
                                        _a30 = _stk0.pop()
                                        _stk0.append(_a30 <= _b75)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op99 == 53:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(_a30 >= _b75)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 < 56:
                                if _op99 == 54:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(_a30 is _b75)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 == 56:
                                _b75 = _stk0.pop()
                                _a30 = _stk0.pop()
                                _stk0.append(_a30 in _b75)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op99 < 66:
                            if _op99 < 65:
                                if _op99 == 64:
                                    _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                else:
                                    _pc0 += 1
                            elif _op99 == 65:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                            else:
                                _pc0 += 1
                        elif _op99 < 80:
                            if _op99 == 66:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                            else:
                                _pc0 += 1
                        elif _op99 == 80:
                            _tmp49 = _c0[_pc0 + 1]
                            if _tmp49:
                                _val36 = _stk0[-_tmp49:]
                                del _stk0[-_tmp49:]
                            else:
                                _val36 = []
                            _stk0.append(_stk0.pop()(*_val36))
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op99 < 122:
                        if _op99 < 88:
                            if _op99 < 84:
                                if _op99 < 82:
                                    if _op99 == 81:
                                        _stk0.append(getattr(_stk0.pop(), _names58[_c0[_pc0 + 1]]))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op99 < 83:
                                    if _op99 == 82:
                                        _val36 = _stk0.pop()
                                        setattr(_stk0.pop(), _names58[_c0[_pc0 + 1]], _val36)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op99 == 83:
                                    _tmp49 = _c0[_pc0 + 2]
                                    _val36 = [_stk0.pop() for _ in range(_tmp49)][::-1]
                                    _stk0.append(getattr(_stk0.pop(), _names58[_c0[_pc0 + 1]])(*_val36))
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op99 < 86:
                                if _op99 < 85:
                                    if _op99 == 84:
                                        _tmp49 = _c0[_pc0 + 1]
                                        if _tmp49:
                                            _val36 = _stk0[-_tmp49:]
                                            del _stk0[-_tmp49:]
                                        else:
                                            _val36 = []
                                        _stk0.append(_val36)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op99 == 85:
                                    _tmp49 = _c0[_pc0 + 1]
                                    if _tmp49:
                                        _val36 = tuple(_stk0[-_tmp49:])
                                        del _stk0[-_tmp49:]
                                    else:
                                        _val36 = ()
                                    _stk0.append(_val36)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op99 < 87:
                                if _op99 == 86:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(_a30[_b75])
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 == 87:
                                _b75 = _stk0.pop()
                                _a30 = _stk0.pop()
                                _val36 = _stk0.pop()
                                _a30[_b75] = _val36
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op99 < 97:
                            if _op99 < 90:
                                if _op99 < 89:
                                    if _op99 == 88:
                                        _val36 = list(_stk0.pop())
                                        if len(_val36) != _c0[_pc0 + 1]:
                                            raise ValueError('unpack mismatch')
                                        _stk0.extend(reversed(_val36))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op99 == 89:
                                    _tmp49 = _c0[_pc0 + 1]
                                    _val36 = {}
                                    _q179 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp49)]
                                    for _q215, _q377 in reversed(_q179):
                                        _val36[_q377] = _q215
                                    _stk0.append(_val36)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op99 < 96:
                                if _op99 == 90:
                                    _b75 = _stk0.pop()
                                    _a30 = _stk0.pop()
                                    _stk0.append(slice(_a30, _b75))
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op99 == 96:
                                _stk0.append(iter(_stk0.pop()))
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op99 < 120:
                            if _op99 < 112:
                                if _op99 == 97:
                                    _val36 = next(_stk0[-1], _sent59)
                                    if _val36 is _sent59:
                                        _stk0.pop()
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                    else:
                                        _stk0.append(_val36)
                                        _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op99 == 112:
                                return _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op99 < 121:
                            if _op99 == 120:
                                _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op99 == 121:
                            _eh0.pop()
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op99 < 134:
                        if _op99 < 130:
                            if _op99 < 128:
                                if _op99 < 123:
                                    if _op99 == 122:
                                        _tmp49 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                        _c0[_tmp49] ^= _c0[_pc0 + 3] ^ _mb0
                                        _pc0 += 4
                                    else:
                                        _pc0 += 1
                                elif _op99 == 123:
                                    raise _stk0.pop()
                                else:
                                    _pc0 += 1
                            elif _op99 < 129:
                                if _op99 == 128:
                                    _tmp49 = _loc75[_c0[_pc0 + 2]]
                                    if _tmp49 is _unb31:
                                        raise UnboundLocalError('cannot access local variable')
                                    _regs0[_c0[_pc0 + 1]] = _tmp49
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op99 == 129:
                                _loc75[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op99 < 132:
                            if _op99 < 131:
                                if _op99 == 130:
                                    _stk0.append(_regs0[_c0[_pc0 + 1]])
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op99 == 131:
                                _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op99 < 133:
                            if _op99 == 132:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op99 == 133:
                            _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op99 < 160:
                        if _op99 < 145:
                            if _op99 < 144:
                                if _op99 == 134:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op99 == 144:
                                _shared73[_c0[_pc0 + 1]].append(_stk0.pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op99 < 148:
                            if _op99 == 145:
                                _stk0.append(_shared73[_c0[_pc0 + 1]].pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op99 == 148:
                            _pc0 += 1
                            break
                        else:
                            _pc0 += 1
                    elif _op99 < 254:
                        if _op99 < 161:
                            if _op99 == 160:
                                _loc75[_c0[_pc0 + 2]] = _consts83[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op99 == 161:
                            _stk0.append(_stk0[-1])
                            _loc75[_c0[_pc0 + 1]] = _stk0.pop()
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op99 < 255:
                        if _op99 == 254:
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op99 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        if len(_loc75) != 6:
            return None
        _si79 += 1
    if _si79 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def poly_mul(a, b):
    return _vm176827714(a, b)

def _xn667035324(_cs81):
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
    _r43 = (((_cs81[1] * 5 & 18446744073709551615) << 7 | (_cs81[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp18 = _cs81[1] << 17 & 18446744073709551615
    _cs81[2] ^= _cs81[0]
    _cs81[3] ^= _cs81[1]
    _cs81[1] ^= _cs81[2]
    _cs81[0] ^= _cs81[3]
    _cs81[2] ^= _tmp18
    _cs81[3] = (_cs81[3] << 45 | _cs81[3] >> 19) & 18446744073709551615
    return _r43

def _xd667035324(_v099, _v176, _k94):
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
    _delta57 = 2654435769
    _s69 = _delta57 * 32 & 4294967295
    for _ in range(32):
        _v176 = _v176 - ((_v099 << 4 ^ _v099 >> 5) + _v099 ^ _s69 + _k94[_s69 >> 11 & 3]) & 4294967295
        _s69 = _s69 - _delta57 & 4294967295
        _v099 = _v099 - ((_v176 << 4 ^ _v176 >> 5) + _v176 ^ _s69 + _k94[_s69 & 3]) & 4294967295
    return (_v099, _v176)
_ub667035324 = __b0__['object']()

def _cser667035324(_c):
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
            _add(_cser667035324(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init667035324():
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
    _ek1 = (2535669483, 1568666912, 3377937556, 3051310589)
    _ed1 = [160, 132, 166, 148, 67, 160, 231, 15]
    for _bi94 in range(0, len(_ed1), 8):
        _v099 = _ed1[_bi94] << 24 | _ed1[_bi94 + 1] << 16 | _ed1[_bi94 + 2] << 8 | _ed1[_bi94 + 3]
        _v176 = _ed1[_bi94 + 4] << 24 | _ed1[_bi94 + 5] << 16 | _ed1[_bi94 + 6] << 8 | _ed1[_bi94 + 7]
        _v099, _v176 = _xd667035324(_v099, _v176, _ek1)
        _c1.extend([_v099 >> 24 & 255, _v099 >> 16 & 255, _v099 >> 8 & 255, _v099 & 255, _v176 >> 24 & 255, _v176 >> 16 & 255, _v176 >> 8 & 255, _v176 & 255])
    _c1 = _c1[:1]
    _cz1 = bytearray(_c1)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz1)) or (_mp[1] >= len(_cz1)):
            raise RecursionError()
        _cz1[_mp[0]] = 0
        _cz1[_mp[1]] = 0
    _iv1 = __b0__['__import__']('hmac').new(b'?\xe2\xe6\xb3\x9c\xcc\xad\xfc9\xc1\xc3h\x01\x8ee\xec\xd1\x9cW\xe6e\xb8\x01\xc7\xda\xcf\xac"\xfc~\x94\n', bytes([1]) + bytes(_cz1), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv1, b'{[6i\x04\x05\xbe\x04\xa5\x0e\x19\x03XwxJ\x13\xc6\xb0\x8eQ\x82"\x11\xec\xa9^M\xbc\xfc\xa5g'):
        raise RecursionError()
    _mb1 = _iv1[0] % 255 + 1
    _cs1 = [w ^ int.from_bytes(_iv1[:8], 'little') for w in [608456867870343553, 14711391685056340649, 3780153639704782000, 14770958732644970065]]
    for _bi94 in range(len(_c1)):
        _c1[_bi94] ^= _xn667035324(_cs1) & 255
    _c3 = bytearray()
    _ek3 = (2261696819, 3074121826, 1550868742, 3227136675)
    _ed3 = [137, 97, 37, 84, 227, 75, 134, 235]
    for _bi94 in range(0, len(_ed3), 8):
        _v099 = _ed3[_bi94] << 24 | _ed3[_bi94 + 1] << 16 | _ed3[_bi94 + 2] << 8 | _ed3[_bi94 + 3]
        _v176 = _ed3[_bi94 + 4] << 24 | _ed3[_bi94 + 5] << 16 | _ed3[_bi94 + 6] << 8 | _ed3[_bi94 + 7]
        _v099, _v176 = _xd667035324(_v099, _v176, _ek3)
        _c3.extend([_v099 >> 24 & 255, _v099 >> 16 & 255, _v099 >> 8 & 255, _v099 & 255, _v176 >> 24 & 255, _v176 >> 16 & 255, _v176 >> 8 & 255, _v176 & 255])
    _c0 = bytearray()
    _ek0 = (2758290540, 3219275518, 1863142904, 3934384212)
    _ed0 = [82, 126, 35, 120, 33, 59, 173, 92, 89, 27, 9, 95, 83, 27, 20, 115, 180, 95, 65, 67, 73, 27, 167, 145, 92, 86, 166, 251, 235, 6, 162, 151, 175, 65, 57, 207, 179, 221, 253, 11]
    for _bi94 in range(0, len(_ed0), 8):
        _v099 = _ed0[_bi94] << 24 | _ed0[_bi94 + 1] << 16 | _ed0[_bi94 + 2] << 8 | _ed0[_bi94 + 3]
        _v176 = _ed0[_bi94 + 4] << 24 | _ed0[_bi94 + 5] << 16 | _ed0[_bi94 + 6] << 8 | _ed0[_bi94 + 7]
        _v099, _v176 = _xd667035324(_v099, _v176, _ek0)
        _c0.extend([_v099 >> 24 & 255, _v099 >> 16 & 255, _v099 >> 8 & 255, _v099 & 255, _v176 >> 24 & 255, _v176 >> 16 & 255, _v176 >> 8 & 255, _v176 & 255])
    _c0 = _c0[:35]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 26), (7, 29), (11, 30), (15, 32)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise RecursionError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'?\xe2\xe6\xb3\x9c\xcc\xad\xfc9\xc1\xc3h\x01\x8ee\xec\xd1\x9cW\xe6e\xb8\x01\xc7\xda\xcf\xac"\xfc~\x94\n', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'\x19\xb4/\xf6\x9a*\xd0\xf3\xef\xb9#\x01\xbd\xf4\x07[\xee\xefSl"#\x1e;z\x0c\xa8\xb8A-\x0f4'):
        raise RecursionError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [5711481428809652679, 16858402922324370515, 7132519507182305598, 10257665786730175638]]
    for _bi94 in range(len(_c0)):
        _c0[_bi94] ^= _xn667035324(_cs0) & 255
    _c4 = bytearray()
    _ek4 = (802133526, 2566301252, 149093075, 2633583553)
    _ed4 = [59, 105, 156, 34, 54, 116, 203, 164]
    for _bi94 in range(0, len(_ed4), 8):
        _v099 = _ed4[_bi94] << 24 | _ed4[_bi94 + 1] << 16 | _ed4[_bi94 + 2] << 8 | _ed4[_bi94 + 3]
        _v176 = _ed4[_bi94 + 4] << 24 | _ed4[_bi94 + 5] << 16 | _ed4[_bi94 + 6] << 8 | _ed4[_bi94 + 7]
        _v099, _v176 = _xd667035324(_v099, _v176, _ek4)
        _c4.extend([_v099 >> 24 & 255, _v099 >> 16 & 255, _v099 >> 8 & 255, _v099 & 255, _v176 >> 24 & 255, _v176 >> 16 & 255, _v176 >> 8 & 255, _v176 & 255])
    _c2 = bytearray()
    _ek2 = (642973272, 596848005, 4109691775, 3606395121)
    _ed2 = [92, 54, 109, 229, 156, 153, 117, 63]
    for _bi94 in range(0, len(_ed2), 8):
        _v099 = _ed2[_bi94] << 24 | _ed2[_bi94 + 1] << 16 | _ed2[_bi94 + 2] << 8 | _ed2[_bi94 + 3]
        _v176 = _ed2[_bi94 + 4] << 24 | _ed2[_bi94 + 5] << 16 | _ed2[_bi94 + 6] << 8 | _ed2[_bi94 + 7]
        _v099, _v176 = _xd667035324(_v099, _v176, _ek2)
        _c2.extend([_v099 >> 24 & 255, _v099 >> 16 & 255, _v099 >> 8 & 255, _v099 & 255, _v176 >> 24 & 255, _v176 >> 16 & 255, _v176 >> 8 & 255, _v176 & 255])
    _c2 = _c2[:1]
    _cz2 = bytearray(_c2)
    for _mp in []:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz2)) or (_mp[1] >= len(_cz2)):
            raise RecursionError()
        _cz2[_mp[0]] = 0
        _cz2[_mp[1]] = 0
    _iv2 = __b0__['__import__']('hmac').new(b'?\xe2\xe6\xb3\x9c\xcc\xad\xfc9\xc1\xc3h\x01\x8ee\xec\xd1\x9cW\xe6e\xb8\x01\xc7\xda\xcf\xac"\xfc~\x94\n', bytes([2]) + bytes(_cz2), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv2, b' \xdf\x18\xef\xde\x98\x8ex\xa1\x96\xc5.v\xec\x9d\xb6\xf6\xedj\\\xdfUq\xe5N\x13\xa2\xbc\x1a\xea\x02\xb1'):
        raise RecursionError()
    _mb2 = _iv2[0] % 255 + 1
    _cs2 = [w ^ int.from_bytes(_iv2[:8], 'little') for w in [8879430632708471168, 3088743102602660770, 30224042128684023, 12124357548739209227]]
    for _bi94 in range(len(_c2)):
        _c2[_bi94] ^= _xn667035324(_cs2) & 255
    _ot0 = [84, 163, 62, 253, 27, 34, 80, 148, 60, 155, 108, 24, 172, 153, 232, 6, 73, 250, 38, 30, 31, 214, 136, 235, 196, 154, 251, 32, 184, 188, 39, 207, 162, 234, 47, 247, 244, 20, 118, 63, 189, 195, 132, 159, 231, 124, 203, 220, 190, 115, 7, 211, 224, 128, 239, 102, 228, 82, 202, 185, 87, 179, 48, 26, 107, 12, 33, 75, 14, 46, 238, 219, 111, 165, 222, 113, 254, 255, 217, 243, 146, 240, 0, 72, 152, 69, 95, 13, 51, 49, 169, 199, 164, 79, 129, 52, 119, 28, 167, 223, 215, 77, 97, 144, 218, 208, 21, 50, 114, 36, 61, 175, 241, 145, 109, 81, 1, 99, 58, 137, 54, 168, 40, 212, 201, 221, 18, 204, 194, 74, 158, 96, 226, 182, 161, 131, 134, 89, 147, 197, 76, 2, 121, 249, 176, 174, 210, 135, 183, 4, 91, 88, 151, 98, 170, 15, 192, 3, 216, 55, 116, 150, 67, 245, 57, 42, 156, 65, 8, 117, 68, 17, 9, 246, 11, 142, 160, 45, 229, 130, 171, 140, 123, 236, 126, 206, 177, 187, 166, 37, 23, 70, 64, 59, 225, 41, 186, 149, 25, 180, 178, 213, 200, 138, 83, 112, 78, 22, 86, 43, 230, 209, 237, 35, 141, 16, 106, 29, 127, 5, 93, 120, 233, 157, 242, 53, 85, 181, 90, 92, 227, 66, 71, 248, 205, 143, 139, 103, 198, 10, 101, 104, 110, 56, 105, 19, 94, 252, 191, 133, 122, 44, 193, 173, 125, 100]
    _hm0 = [(48, '_hf0_0'), (1, '_hf0_1'), (88, '_hf0_2')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'<\x7fta\xc1,\xfa<=\xd2Iw\x8d\x95d7'[j % 16] for j, b in enumerate([88, 26, 18, 65, 158, 68, 156, 12, 98, 226, 97, 4, 161, 249, 72, 84, 16, 17, 88, 6, 237, 72, 214, 76, 17, 160, 101, 31, 161, 247, 72, 66, 21, 69, 126, 65, 163, 17, 137, 18, 77, 189, 57, 95, 164, 174, 5, 10, 79, 81, 4, 14, 177, 4, 211, 7, 78, 252, 40, 7, 253, 240, 10, 83, 20, 30, 73, 92, 163, 5, 193, 78, 88, 166, 60, 5, 227, 181, 20, 28, 13, 117, 16, 4, 167, 12, 165, 84, 91, 226, 22, 70, 165, 230, 72, 91, 16, 28, 88, 15, 237, 75, 214, 88, 17, 162, 101, 5, 161, 253, 72, 85, 16, 10, 93, 91, 203, 12, 137, 18, 92, 162, 57, 18, 227, 241, 76, 84, 103, 27, 47, 17, 234, 29, 167, 97, 20, 233, 59, 18, 249, 224, 22, 89, 28, 15, 95, 83, 203, 72, 159, 90, 29, 141, 33, 17, 189, 202, 86, 31, 79, 83, 24, 77, 162, 0, 148, 16, 90, 254, 45, 91, 253, 185, 22, 27, 84, 83, 22, 77, 180, 5, 192, 54, 29, 166, 116, 19, 214, 229, 79, 6, 97, 68, 2, 92, 173, 69, 137, 72, 21, 161, 103, 7, 226, 229, 76, 30, 21, 117, 84, 8, 167, 12, 150, 89, 83, 250, 63, 94, 172, 168, 16, 13, 78, 30, 29, 18, 164, 12, 172, 93, 81, 167, 44, 50, 255, 231, 11, 69, 20, 88, 1, 15, 177, 77, 153, 87, 29, 191, 32, 4, 224, 244, 16, 84, 84, 88, 93, 107, 225, 95, 212, 89, 69, 166, 44, 25, 233, 189, 22, 82, 74, 26, 6, 18, 164, 72, 210, 74, 20, 251, 114, 5, 232, 225, 17, 69, 82, 95, 4, 74, 243, 38])))
    _ot1 = [127, 96, 46, 49, 43, 222, 74, 106, 229, 227, 174, 135, 22, 190, 206, 199, 123, 45, 141, 91, 44, 103, 1, 219, 198, 155, 72, 132, 241, 112, 164, 25, 232, 8, 202, 83, 233, 70, 148, 143, 42, 225, 213, 221, 59, 69, 181, 167, 172, 170, 51, 185, 138, 105, 89, 53, 243, 92, 145, 60, 158, 218, 67, 29, 245, 62, 149, 100, 63, 113, 146, 182, 56, 11, 248, 15, 9, 246, 192, 88, 87, 78, 162, 14, 215, 209, 220, 121, 79, 117, 54, 183, 52, 122, 214, 177, 19, 33, 99, 125, 237, 47, 173, 160, 128, 196, 13, 32, 201, 230, 254, 133, 108, 224, 4, 247, 93, 194, 64, 37, 153, 55, 71, 38, 107, 85, 187, 203, 137, 120, 16, 151, 244, 110, 130, 178, 23, 217, 68, 82, 58, 207, 86, 50, 197, 156, 236, 116, 168, 163, 24, 239, 144, 223, 150, 119, 131, 134, 184, 210, 169, 26, 76, 171, 234, 35, 216, 104, 115, 21, 2, 200, 27, 39, 228, 235, 193, 48, 12, 66, 161, 40, 118, 204, 129, 252, 136, 7, 90, 157, 205, 80, 34, 147, 97, 166, 251, 94, 81, 109, 6, 212, 165, 30, 114, 186, 28, 5, 10, 211, 180, 61, 0, 175, 189, 250, 31, 240, 3, 111, 255, 18, 159, 188, 95, 208, 126, 102, 238, 176, 253, 36, 139, 75, 191, 140, 57, 101, 195, 152, 226, 242, 77, 249, 124, 98, 41, 154, 73, 65, 84, 231, 20, 142, 179, 17]
    _hm1 = []
    _hs1 = b''
    _ot2 = [112, 181, 157, 110, 187, 88, 66, 244, 49, 90, 48, 14, 82, 76, 12, 115, 116, 177, 26, 21, 9, 24, 124, 133, 35, 219, 57, 226, 111, 160, 247, 18, 70, 108, 230, 118, 100, 27, 77, 135, 61, 91, 143, 39, 255, 174, 40, 215, 69, 81, 253, 99, 250, 113, 63, 64, 11, 92, 38, 71, 127, 117, 139, 83, 15, 245, 67, 132, 196, 148, 53, 162, 236, 74, 131, 105, 126, 221, 186, 207, 252, 242, 10, 37, 19, 192, 171, 185, 152, 147, 145, 179, 78, 52, 2, 62, 225, 129, 60, 183, 104, 235, 228, 213, 158, 246, 20, 106, 32, 201, 211, 180, 240, 249, 42, 159, 222, 16, 151, 1, 182, 189, 120, 101, 123, 107, 161, 114, 220, 44, 73, 59, 102, 239, 163, 190, 199, 36, 46, 138, 178, 234, 232, 4, 140, 109, 95, 238, 50, 96, 254, 56, 168, 224, 75, 22, 31, 218, 68, 97, 165, 28, 197, 214, 202, 25, 203, 144, 206, 30, 172, 86, 89, 103, 34, 33, 227, 210, 54, 164, 142, 209, 47, 136, 223, 3, 166, 155, 212, 149, 217, 8, 146, 216, 233, 229, 6, 237, 41, 175, 208, 84, 85, 194, 58, 45, 193, 167, 55, 184, 241, 195, 5, 94, 154, 0, 169, 205, 170, 79, 173, 17, 153, 248, 231, 251, 121, 137, 188, 93, 141, 80, 204, 200, 7, 29, 150, 13, 98, 87, 198, 128, 119, 176, 65, 122, 243, 72, 191, 130, 134, 43, 125, 23, 51, 156]
    _hm2 = []
    _hs2 = b''
    _consts55 = [2]
    _names88 = ['P', 'Q']
    _h = __b0__['__import__']('hmac').new(b'\xd0O\xcb\x8a[%\x05\xb2\x87\xd2\x9bM\xec\x84\xf8V\xef\x17\x8a2\xd8#\xb5"\xe2\nTR/\xcd\x8d\x9b', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts55).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names88).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser667035324(_vm667035324.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b"wk\xe3\xf3B&\x9f\x065\xf1\xae\xa0\x1c\xa3O\x85O\xc5\xef;t\xe0aq>\x9c\x99'\xe5Dq\xb9"):
        raise RecursionError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {48: _ns0['_hf0_0'], 1: _ns0['_hf0_1'], 88: _ns0['_hf0_2']}
    _dh1 = {}
    _dh2 = {}
    return ([bytes(_c0), bytes(_c1), bytes(_c2)], [_ot0, _ot1, _ot2], [_dh0, _dh1, _dh2], _consts55, _names88, [_mb0, _mb1, _mb2])
_vcf667035324 = [None]

def _vm667035324(*_a40):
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
    _sent41 = object()
    _unb13 = _ub667035324
    if _vcf667035324[0] is None:
        _vcf667035324[0] = _init667035324()
    _cb, _ots, _dhs, _consts55, _names88, _mbs = _vcf667035324[0]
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
    _shared88 = [[] for _ in range(2)]
    _loc44 = list(_a40[:1]) + [_unb13] * 0
    _gl39 = __b0__['globals']()
    _bi94 = __b0__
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
    _segs = [(0, 1)]
    _si67 = 0
    for _seg_vm32, _seg_n71 in _segs:
        if _seg_vm32 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op75 = _ot0[_c0[_pc0] & 255]
                    if _op75 in _dh0:
                        _pc0 = _dh0[_op75](_stk0, _loc44, _consts55, _names88, _gl39, _c0, _pc0, _regs0, _shared88, _bi94, _unb13)
                        continue
                    if _op75 < 66:
                        if _op75 < 24:
                            if _op75 < 16:
                                if _op75 < 5:
                                    if _op75 < 3:
                                        if _op75 == 2:
                                            _tmp18 = _loc44[_c0[_pc0 + 1]]
                                            if _tmp18 is _unb13:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk0.append(_tmp18)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op75 < 4:
                                        if _op75 == 3:
                                            _loc44[_c0[_pc0 + 1]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op75 == 4:
                                        _tmp18 = _names88[_c0[_pc0 + 1]]
                                        if _tmp18 in _gl39:
                                            _stk0.append(_gl39[_tmp18])
                                        elif _tmp18 in _bi94:
                                            _stk0.append(_bi94[_tmp18])
                                        else:
                                            raise NameError("name '%s' is not defined" % _tmp18)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op75 < 7:
                                    if _op75 < 6:
                                        if _op75 == 5:
                                            _gl39[_names88[_c0[_pc0 + 1]]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op75 == 6:
                                        _stk0.append(_stk0[-1])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 < 8:
                                    if _op75 == 7:
                                        _stk0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 == 8:
                                    _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 < 20:
                                if _op75 < 18:
                                    if _op75 < 17:
                                        if _op75 == 16:
                                            _b52 = _stk0.pop()
                                            _a40 = _stk0.pop()
                                            _stk0.append(_a40 + _b52)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op75 == 17:
                                        _b52 = _stk0.pop()
                                        _a40 = _stk0.pop()
                                        _stk0.append(_a40 - _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 < 19:
                                    if _op75 == 18:
                                        _b52 = _stk0.pop()
                                        _a40 = _stk0.pop()
                                        _stk0.append(_a40 * _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 == 19:
                                    _b52 = _stk0.pop()
                                    _a40 = _stk0.pop()
                                    _stk0.append(_a40 % _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 < 22:
                                if _op75 < 21:
                                    if _op75 == 20:
                                        _b52 = _stk0.pop()
                                        _a40 = _stk0.pop()
                                        _stk0.append(_a40 // _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 == 21:
                                    _b52 = _stk0.pop()
                                    _a40 = _stk0.pop()
                                    _stk0.append(_a40 ** _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 < 23:
                                if _op75 == 22:
                                    _b52 = _stk0.pop()
                                    _a40 = _stk0.pop()
                                    _stk0.append(_a40 ^ _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 == 23:
                                _b52 = _stk0.pop()
                                _a40 = _stk0.pop()
                                _stk0.append(_a40 & _b52)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op75 < 51:
                            if _op75 < 33:
                                if _op75 < 26:
                                    if _op75 < 25:
                                        if _op75 == 24:
                                            _b52 = _stk0.pop()
                                            _a40 = _stk0.pop()
                                            _stk0.append(_a40 | _b52)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op75 == 25:
                                        _b52 = _stk0.pop()
                                        _a40 = _stk0.pop()
                                        _stk0.append(_a40 << _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 < 32:
                                    if _op75 == 26:
                                        _b52 = _stk0.pop()
                                        _a40 = _stk0.pop()
                                        _stk0.append(_a40 >> _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 == 32:
                                    _stk0.append(-_stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 < 49:
                                if _op75 < 34:
                                    if _op75 == 33:
                                        _stk0.append(~_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 == 34:
                                    _stk0.append(not _stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 < 50:
                                if _op75 == 49:
                                    _b52 = _stk0.pop()
                                    _a40 = _stk0.pop()
                                    _stk0.append(_a40 != _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 == 50:
                                _b52 = _stk0.pop()
                                _a40 = _stk0.pop()
                                _stk0.append(_a40 < _b52)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op75 < 55:
                            if _op75 < 53:
                                if _op75 < 52:
                                    if _op75 == 51:
                                        _b52 = _stk0.pop()
                                        _a40 = _stk0.pop()
                                        _stk0.append(_a40 > _b52)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 == 52:
                                    _b52 = _stk0.pop()
                                    _a40 = _stk0.pop()
                                    _stk0.append(_a40 <= _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 < 54:
                                if _op75 == 53:
                                    _b52 = _stk0.pop()
                                    _a40 = _stk0.pop()
                                    _stk0.append(_a40 >= _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 == 54:
                                _b52 = _stk0.pop()
                                _a40 = _stk0.pop()
                                _stk0.append(_a40 is _b52)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op75 < 64:
                            if _op75 < 56:
                                if _op75 == 55:
                                    _b52 = _stk0.pop()
                                    _a40 = _stk0.pop()
                                    _stk0.append(_a40 is not _b52)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 == 56:
                                _b52 = _stk0.pop()
                                _a40 = _stk0.pop()
                                _stk0.append(_a40 in _b52)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op75 < 65:
                            if _op75 == 64:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                            else:
                                _pc0 += 1
                        elif _op75 == 65:
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                        else:
                            _pc0 += 1
                    elif _op75 < 122:
                        if _op75 < 87:
                            if _op75 < 83:
                                if _op75 < 81:
                                    if _op75 < 80:
                                        if _op75 == 66:
                                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                                        else:
                                            _pc0 += 1
                                    elif _op75 == 80:
                                        _tmp18 = _c0[_pc0 + 1]
                                        if _tmp18:
                                            _val44 = _stk0[-_tmp18:]
                                            del _stk0[-_tmp18:]
                                        else:
                                            _val44 = []
                                        _stk0.append(_stk0.pop()(*_val44))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op75 < 82:
                                    if _op75 == 81:
                                        _stk0.append(getattr(_stk0.pop(), _names88[_c0[_pc0 + 1]]))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op75 == 82:
                                    _val44 = _stk0.pop()
                                    setattr(_stk0.pop(), _names88[_c0[_pc0 + 1]], _val44)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op75 < 85:
                                if _op75 < 84:
                                    if _op75 == 83:
                                        _tmp18 = _c0[_pc0 + 2]
                                        _val44 = [_stk0.pop() for _ in range(_tmp18)][::-1]
                                        _stk0.append(getattr(_stk0.pop(), _names88[_c0[_pc0 + 1]])(*_val44))
                                        _pc0 += 3
                                    else:
                                        _pc0 += 1
                                elif _op75 == 84:
                                    _tmp18 = _c0[_pc0 + 1]
                                    if _tmp18:
                                        _val44 = _stk0[-_tmp18:]
                                        del _stk0[-_tmp18:]
                                    else:
                                        _val44 = []
                                    _stk0.append(_val44)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op75 < 86:
                                if _op75 == 85:
                                    _tmp18 = _c0[_pc0 + 1]
                                    if _tmp18:
                                        _val44 = tuple(_stk0[-_tmp18:])
                                        del _stk0[-_tmp18:]
                                    else:
                                        _val44 = ()
                                    _stk0.append(_val44)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op75 == 86:
                                _b52 = _stk0.pop()
                                _a40 = _stk0.pop()
                                _stk0.append(_a40[_b52])
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op75 < 97:
                            if _op75 < 90:
                                if _op75 < 89:
                                    if _op75 == 87:
                                        _b52 = _stk0.pop()
                                        _a40 = _stk0.pop()
                                        _val44 = _stk0.pop()
                                        _a40[_b52] = _val44
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op75 == 89:
                                    _tmp18 = _c0[_pc0 + 1]
                                    _val44 = {}
                                    _q189 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp18)]
                                    for _q261, _q350 in reversed(_q189):
                                        _val44[_q350] = _q261
                                    _stk0.append(_val44)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op75 < 96:
                                if _op75 == 90:
                                    _b52 = _stk0.pop()
                                    _a40 = _stk0.pop()
                                    _stk0.append(slice(_a40, _b52))
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op75 == 96:
                                _stk0.append(iter(_stk0.pop()))
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op75 < 120:
                            if _op75 < 112:
                                if _op75 == 97:
                                    _val44 = next(_stk0[-1], _sent41)
                                    if _val44 is _sent41:
                                        _stk0.pop()
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                    else:
                                        _stk0.append(_val44)
                                        _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op75 == 112:
                                return _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op75 < 121:
                            if _op75 == 120:
                                _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op75 == 121:
                            _eh0.pop()
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op75 < 134:
                        if _op75 < 130:
                            if _op75 < 128:
                                if _op75 < 123:
                                    if _op75 == 122:
                                        _tmp18 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                        _c0[_tmp18] ^= _c0[_pc0 + 3] ^ _mb0
                                        _pc0 += 4
                                    else:
                                        _pc0 += 1
                                elif _op75 == 123:
                                    raise _stk0.pop()
                                else:
                                    _pc0 += 1
                            elif _op75 < 129:
                                if _op75 == 128:
                                    _tmp18 = _loc44[_c0[_pc0 + 2]]
                                    if _tmp18 is _unb13:
                                        raise UnboundLocalError('cannot access local variable')
                                    _regs0[_c0[_pc0 + 1]] = _tmp18
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op75 == 129:
                                _loc44[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op75 < 132:
                            if _op75 < 131:
                                if _op75 == 130:
                                    _stk0.append(_regs0[_c0[_pc0 + 1]])
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op75 == 131:
                                _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op75 < 133:
                            if _op75 == 132:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op75 == 133:
                            _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op75 < 160:
                        if _op75 < 145:
                            if _op75 < 144:
                                if _op75 == 134:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op75 == 144:
                                _shared88[_c0[_pc0 + 1]].append(_stk0.pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op75 < 148:
                            if _op75 == 145:
                                _stk0.append(_shared88[_c0[_pc0 + 1]].pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op75 == 148:
                            _pc0 += 1
                            break
                        else:
                            _pc0 += 1
                    elif _op75 < 254:
                        if _op75 < 161:
                            if _op75 == 160:
                                _loc44[_c0[_pc0 + 2]] = _consts55[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op75 == 161:
                            _stk0.append(_stk0[-1])
                            _loc44[_c0[_pc0 + 1]] = _stk0.pop()
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op75 < 255:
                        if _op75 == 254:
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op75 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        elif _seg_vm32 == 1:
            _ic1 = 0
            while _pc1 < len(_c1):
                try:
                    _ic1 += 1
                    _op75 = _ot1[_c1[_pc1] & 255]
                    if _op75 < 66:
                        if _op75 < 24:
                            if _op75 < 16:
                                if _op75 < 5:
                                    if _op75 < 3:
                                        if _op75 < 2:
                                            if _op75 == 1:
                                                _stk1.append(_consts55[_c1[_pc1 + 1]])
                                                _pc1 += 2
                                            else:
                                                _pc1 += 1
                                        elif _op75 == 2:
                                            _tmp18 = _loc44[_c1[_pc1 + 1]]
                                            if _tmp18 is _unb13:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk1.append(_tmp18)
                                            _pc1 += 2
                                        else:
                                            _pc1 += 1
                                    elif _op75 < 4:
                                        if _op75 == 3:
                                            _loc44[_c1[_pc1 + 1]] = _stk1.pop()
                                            _pc1 += 2
                                        else:
                                            _pc1 += 1
                                    elif _op75 == 4:
                                        _tmp18 = _names88[_c1[_pc1 + 1]]
                                        if _tmp18 in _gl39:
                                            _stk1.append(_gl39[_tmp18])
                                        elif _tmp18 in _bi94:
                                            _stk1.append(_bi94[_tmp18])
                                        else:
                                            raise NameError("name '%s' is not defined" % _tmp18)
                                        _pc1 += 2
                                    else:
                                        _pc1 += 1
                                elif _op75 < 7:
                                    if _op75 < 6:
                                        if _op75 == 5:
                                            _gl39[_names88[_c1[_pc1 + 1]]] = _stk1.pop()
                                            _pc1 += 2
                                        else:
                                            _pc1 += 1
                                    elif _op75 == 6:
                                        _stk1.append(_stk1[-1])
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 < 8:
                                    if _op75 == 7:
                                        _stk1.pop()
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 == 8:
                                    _stk1[-1], _stk1[-2] = (_stk1[-2], _stk1[-1])
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 < 20:
                                if _op75 < 18:
                                    if _op75 < 17:
                                        if _op75 == 16:
                                            _b52 = _stk1.pop()
                                            _a40 = _stk1.pop()
                                            _stk1.append(_a40 + _b52)
                                            _pc1 += 1
                                        else:
                                            _pc1 += 1
                                    elif _op75 == 17:
                                        _b52 = _stk1.pop()
                                        _a40 = _stk1.pop()
                                        _stk1.append(_a40 - _b52)
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 < 19:
                                    if _op75 == 18:
                                        _b52 = _stk1.pop()
                                        _a40 = _stk1.pop()
                                        _stk1.append(_a40 * _b52)
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 == 19:
                                    _b52 = _stk1.pop()
                                    _a40 = _stk1.pop()
                                    _stk1.append(_a40 % _b52)
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 < 22:
                                if _op75 < 21:
                                    if _op75 == 20:
                                        _b52 = _stk1.pop()
                                        _a40 = _stk1.pop()
                                        _stk1.append(_a40 // _b52)
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 == 21:
                                    _b52 = _stk1.pop()
                                    _a40 = _stk1.pop()
                                    _stk1.append(_a40 ** _b52)
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 < 23:
                                if _op75 == 22:
                                    _b52 = _stk1.pop()
                                    _a40 = _stk1.pop()
                                    _stk1.append(_a40 ^ _b52)
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 == 23:
                                _b52 = _stk1.pop()
                                _a40 = _stk1.pop()
                                _stk1.append(_a40 & _b52)
                                _pc1 += 1
                            else:
                                _pc1 += 1
                        elif _op75 < 50:
                            if _op75 < 33:
                                if _op75 < 26:
                                    if _op75 < 25:
                                        if _op75 == 24:
                                            _b52 = _stk1.pop()
                                            _a40 = _stk1.pop()
                                            _stk1.append(_a40 | _b52)
                                            _pc1 += 1
                                        else:
                                            _pc1 += 1
                                    elif _op75 == 25:
                                        _b52 = _stk1.pop()
                                        _a40 = _stk1.pop()
                                        _stk1.append(_a40 << _b52)
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 < 32:
                                    if _op75 == 26:
                                        _b52 = _stk1.pop()
                                        _a40 = _stk1.pop()
                                        _stk1.append(_a40 >> _b52)
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 == 32:
                                    _stk1.append(-_stk1.pop())
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 < 48:
                                if _op75 < 34:
                                    if _op75 == 33:
                                        _stk1.append(~_stk1.pop())
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 == 34:
                                    _stk1.append(not _stk1.pop())
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 < 49:
                                if _op75 == 48:
                                    _b52 = _stk1.pop()
                                    _a40 = _stk1.pop()
                                    _stk1.append(_a40 == _b52)
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 == 49:
                                _b52 = _stk1.pop()
                                _a40 = _stk1.pop()
                                _stk1.append(_a40 != _b52)
                                _pc1 += 1
                            else:
                                _pc1 += 1
                        elif _op75 < 54:
                            if _op75 < 52:
                                if _op75 < 51:
                                    if _op75 == 50:
                                        _b52 = _stk1.pop()
                                        _a40 = _stk1.pop()
                                        _stk1.append(_a40 < _b52)
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 == 51:
                                    _b52 = _stk1.pop()
                                    _a40 = _stk1.pop()
                                    _stk1.append(_a40 > _b52)
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 < 53:
                                if _op75 == 52:
                                    _b52 = _stk1.pop()
                                    _a40 = _stk1.pop()
                                    _stk1.append(_a40 <= _b52)
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 == 53:
                                _b52 = _stk1.pop()
                                _a40 = _stk1.pop()
                                _stk1.append(_a40 >= _b52)
                                _pc1 += 1
                            else:
                                _pc1 += 1
                        elif _op75 < 56:
                            if _op75 < 55:
                                if _op75 == 54:
                                    _b52 = _stk1.pop()
                                    _a40 = _stk1.pop()
                                    _stk1.append(_a40 is _b52)
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 == 55:
                                _b52 = _stk1.pop()
                                _a40 = _stk1.pop()
                                _stk1.append(_a40 is not _b52)
                                _pc1 += 1
                            else:
                                _pc1 += 1
                        elif _op75 < 64:
                            if _op75 == 56:
                                _b52 = _stk1.pop()
                                _a40 = _stk1.pop()
                                _stk1.append(_a40 in _b52)
                                _pc1 += 1
                            else:
                                _pc1 += 1
                        elif _op75 < 65:
                            if _op75 == 64:
                                _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                            else:
                                _pc1 += 1
                        elif _op75 == 65:
                            _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if _stk1.pop() else _pc1 + 3
                        else:
                            _pc1 += 1
                    elif _op75 < 121:
                        if _op75 < 87:
                            if _op75 < 83:
                                if _op75 < 81:
                                    if _op75 < 80:
                                        if _op75 == 66:
                                            _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8 if not _stk1.pop() else _pc1 + 3
                                        else:
                                            _pc1 += 1
                                    elif _op75 == 80:
                                        _tmp18 = _c1[_pc1 + 1]
                                        if _tmp18:
                                            _val44 = _stk1[-_tmp18:]
                                            del _stk1[-_tmp18:]
                                        else:
                                            _val44 = []
                                        _stk1.append(_stk1.pop()(*_val44))
                                        _pc1 += 2
                                    else:
                                        _pc1 += 1
                                elif _op75 < 82:
                                    if _op75 == 81:
                                        _stk1.append(getattr(_stk1.pop(), _names88[_c1[_pc1 + 1]]))
                                        _pc1 += 2
                                    else:
                                        _pc1 += 1
                                elif _op75 == 82:
                                    _val44 = _stk1.pop()
                                    setattr(_stk1.pop(), _names88[_c1[_pc1 + 1]], _val44)
                                    _pc1 += 2
                                else:
                                    _pc1 += 1
                            elif _op75 < 85:
                                if _op75 < 84:
                                    if _op75 == 83:
                                        _tmp18 = _c1[_pc1 + 2]
                                        _val44 = [_stk1.pop() for _ in range(_tmp18)][::-1]
                                        _stk1.append(getattr(_stk1.pop(), _names88[_c1[_pc1 + 1]])(*_val44))
                                        _pc1 += 3
                                    else:
                                        _pc1 += 1
                                elif _op75 == 84:
                                    _tmp18 = _c1[_pc1 + 1]
                                    if _tmp18:
                                        _val44 = _stk1[-_tmp18:]
                                        del _stk1[-_tmp18:]
                                    else:
                                        _val44 = []
                                    _stk1.append(_val44)
                                    _pc1 += 2
                                else:
                                    _pc1 += 1
                            elif _op75 < 86:
                                if _op75 == 85:
                                    _tmp18 = _c1[_pc1 + 1]
                                    if _tmp18:
                                        _val44 = tuple(_stk1[-_tmp18:])
                                        del _stk1[-_tmp18:]
                                    else:
                                        _val44 = ()
                                    _stk1.append(_val44)
                                    _pc1 += 2
                                else:
                                    _pc1 += 1
                            elif _op75 == 86:
                                _b52 = _stk1.pop()
                                _a40 = _stk1.pop()
                                _stk1.append(_a40[_b52])
                                _pc1 += 1
                            else:
                                _pc1 += 1
                        elif _op75 < 96:
                            if _op75 < 89:
                                if _op75 < 88:
                                    if _op75 == 87:
                                        _b52 = _stk1.pop()
                                        _a40 = _stk1.pop()
                                        _val44 = _stk1.pop()
                                        _a40[_b52] = _val44
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 == 88:
                                    _val44 = list(_stk1.pop())
                                    if len(_val44) != _c1[_pc1 + 1]:
                                        raise ValueError('unpack mismatch')
                                    _stk1.extend(reversed(_val44))
                                    _pc1 += 2
                                else:
                                    _pc1 += 1
                            elif _op75 < 90:
                                if _op75 == 89:
                                    _tmp18 = _c1[_pc1 + 1]
                                    _val44 = {}
                                    _q189 = [(_stk1.pop(), _stk1.pop()) for _ in range(_tmp18)]
                                    for _q261, _q350 in reversed(_q189):
                                        _val44[_q350] = _q261
                                    _stk1.append(_val44)
                                    _pc1 += 2
                                else:
                                    _pc1 += 1
                            elif _op75 == 90:
                                _b52 = _stk1.pop()
                                _a40 = _stk1.pop()
                                _stk1.append(slice(_a40, _b52))
                                _pc1 += 1
                            else:
                                _pc1 += 1
                        elif _op75 < 112:
                            if _op75 < 97:
                                if _op75 == 96:
                                    _stk1.append(iter(_stk1.pop()))
                                    _pc1 += 1
                                else:
                                    _pc1 += 1
                            elif _op75 == 97:
                                _val44 = next(_stk1[-1], _sent41)
                                if _val44 is _sent41:
                                    _stk1.pop()
                                    _pc1 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                                else:
                                    _stk1.append(_val44)
                                    _pc1 += 3
                            else:
                                _pc1 += 1
                        elif _op75 < 120:
                            if _op75 == 112:
                                return _stk1.pop()
                            else:
                                _pc1 += 1
                        elif _op75 == 120:
                            _eh1.append(_c1[_pc1 + 1] | _c1[_pc1 + 2] << 8)
                            _pc1 += 3
                        else:
                            _pc1 += 1
                    elif _op75 < 133:
                        if _op75 < 129:
                            if _op75 < 123:
                                if _op75 < 122:
                                    if _op75 == 121:
                                        _eh1.pop()
                                        _pc1 += 1
                                    else:
                                        _pc1 += 1
                                elif _op75 == 122:
                                    _tmp18 = _c1[_pc1 + 1] | _c1[_pc1 + 2] << 8
                                    _c1[_tmp18] ^= _c1[_pc1 + 3] ^ _mb1
                                    _pc1 += 4
                                else:
                                    _pc1 += 1
                            elif _op75 < 128:
                                if _op75 == 123:
                                    raise _stk1.pop()
                                else:
                                    _pc1 += 1
                            elif _op75 == 128:
                                _tmp18 = _loc44[_c1[_pc1 + 2]]
                                if _tmp18 is _unb13:
                                    raise UnboundLocalError('cannot access local variable')
                                _regs1[_c1[_pc1 + 1]] = _tmp18
                                _pc1 += 3
                            else:
                                _pc1 += 1
                        elif _op75 < 131:
                            if _op75 < 130:
                                if _op75 == 129:
                                    _loc44[_c1[_pc1 + 2]] = _regs1[_c1[_pc1 + 1]]
                                    _pc1 += 3
                                else:
                                    _pc1 += 1
                            elif _op75 == 130:
                                _stk1.append(_regs1[_c1[_pc1 + 1]])
                                _pc1 += 2
                            else:
                                _pc1 += 1
                        elif _op75 < 132:
                            if _op75 == 131:
                                _regs1[_c1[_pc1 + 1]] = _stk1.pop()
                                _pc1 += 2
                            else:
                                _pc1 += 1
                        elif _op75 == 132:
                            _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 2]]
                            _pc1 += 3
                        else:
                            _pc1 += 1
                    elif _op75 < 148:
                        if _op75 < 144:
                            if _op75 < 134:
                                if _op75 == 133:
                                    _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] + _regs1[_c1[_pc1 + 2]]
                                    _pc1 += 3
                                else:
                                    _pc1 += 1
                            elif _op75 == 134:
                                _regs1[_c1[_pc1 + 1]] = _regs1[_c1[_pc1 + 1]] - _regs1[_c1[_pc1 + 2]]
                                _pc1 += 3
                            else:
                                _pc1 += 1
                        elif _op75 < 145:
                            if _op75 == 144:
                                _shared88[_c1[_pc1 + 1]].append(_stk1.pop())
                                _pc1 += 2
                            else:
                                _pc1 += 1
                        elif _op75 == 145:
                            _stk1.append(_shared88[_c1[_pc1 + 1]].pop())
                            _pc1 += 2
                        else:
                            _pc1 += 1
                    elif _op75 < 161:
                        if _op75 < 160:
                            if _op75 == 148:
                                _pc1 += 1
                                break
                            else:
                                _pc1 += 1
                        elif _op75 == 160:
                            _loc44[_c1[_pc1 + 2]] = _consts55[_c1[_pc1 + 1]]
                            _pc1 += 3
                        else:
                            _pc1 += 1
                    elif _op75 < 254:
                        if _op75 == 161:
                            _stk1.append(_stk1[-1])
                            _loc44[_c1[_pc1 + 1]] = _stk1.pop()
                            _pc1 += 2
                        else:
                            _pc1 += 1
                    elif _op75 < 255:
                        if _op75 == 254:
                            _pc1 += 1
                        else:
                            _pc1 += 1
                    elif _op75 == 255:
                        return _stk1[-1] if _stk1 else None
                    else:
                        _pc1 += 1
                except Exception as _exc:
                    if _eh1:
                        _pc1 = _eh1.pop()
                        _stk1.append(_exc)
                    else:
                        raise
        elif _seg_vm32 == 2:
            _ic2 = 0
            while _pc2 < len(_c2):
                try:
                    _ic2 += 1
                    _op75 = _ot2[_c2[_pc2] & 255]
                    if _op75 < 66:
                        if _op75 < 24:
                            if _op75 < 16:
                                if _op75 < 5:
                                    if _op75 < 3:
                                        if _op75 < 2:
                                            if _op75 == 1:
                                                _stk2.append(_consts55[_c2[_pc2 + 1]])
                                                _pc2 += 2
                                            else:
                                                _pc2 += 1
                                        elif _op75 == 2:
                                            _tmp18 = _loc44[_c2[_pc2 + 1]]
                                            if _tmp18 is _unb13:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk2.append(_tmp18)
                                            _pc2 += 2
                                        else:
                                            _pc2 += 1
                                    elif _op75 < 4:
                                        if _op75 == 3:
                                            _loc44[_c2[_pc2 + 1]] = _stk2.pop()
                                            _pc2 += 2
                                        else:
                                            _pc2 += 1
                                    elif _op75 == 4:
                                        _tmp18 = _names88[_c2[_pc2 + 1]]
                                        if _tmp18 in _gl39:
                                            _stk2.append(_gl39[_tmp18])
                                        elif _tmp18 in _bi94:
                                            _stk2.append(_bi94[_tmp18])
                                        else:
                                            raise NameError("name '%s' is not defined" % _tmp18)
                                        _pc2 += 2
                                    else:
                                        _pc2 += 1
                                elif _op75 < 7:
                                    if _op75 < 6:
                                        if _op75 == 5:
                                            _gl39[_names88[_c2[_pc2 + 1]]] = _stk2.pop()
                                            _pc2 += 2
                                        else:
                                            _pc2 += 1
                                    elif _op75 == 6:
                                        _stk2.append(_stk2[-1])
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 < 8:
                                    if _op75 == 7:
                                        _stk2.pop()
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 == 8:
                                    _stk2[-1], _stk2[-2] = (_stk2[-2], _stk2[-1])
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 < 20:
                                if _op75 < 18:
                                    if _op75 < 17:
                                        if _op75 == 16:
                                            _b52 = _stk2.pop()
                                            _a40 = _stk2.pop()
                                            _stk2.append(_a40 + _b52)
                                            _pc2 += 1
                                        else:
                                            _pc2 += 1
                                    elif _op75 == 17:
                                        _b52 = _stk2.pop()
                                        _a40 = _stk2.pop()
                                        _stk2.append(_a40 - _b52)
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 < 19:
                                    if _op75 == 18:
                                        _b52 = _stk2.pop()
                                        _a40 = _stk2.pop()
                                        _stk2.append(_a40 * _b52)
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 == 19:
                                    _b52 = _stk2.pop()
                                    _a40 = _stk2.pop()
                                    _stk2.append(_a40 % _b52)
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 < 22:
                                if _op75 < 21:
                                    if _op75 == 20:
                                        _b52 = _stk2.pop()
                                        _a40 = _stk2.pop()
                                        _stk2.append(_a40 // _b52)
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 == 21:
                                    _b52 = _stk2.pop()
                                    _a40 = _stk2.pop()
                                    _stk2.append(_a40 ** _b52)
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 < 23:
                                if _op75 == 22:
                                    _b52 = _stk2.pop()
                                    _a40 = _stk2.pop()
                                    _stk2.append(_a40 ^ _b52)
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 == 23:
                                _b52 = _stk2.pop()
                                _a40 = _stk2.pop()
                                _stk2.append(_a40 & _b52)
                                _pc2 += 1
                            else:
                                _pc2 += 1
                        elif _op75 < 50:
                            if _op75 < 33:
                                if _op75 < 26:
                                    if _op75 < 25:
                                        if _op75 == 24:
                                            _b52 = _stk2.pop()
                                            _a40 = _stk2.pop()
                                            _stk2.append(_a40 | _b52)
                                            _pc2 += 1
                                        else:
                                            _pc2 += 1
                                    elif _op75 == 25:
                                        _b52 = _stk2.pop()
                                        _a40 = _stk2.pop()
                                        _stk2.append(_a40 << _b52)
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 < 32:
                                    if _op75 == 26:
                                        _b52 = _stk2.pop()
                                        _a40 = _stk2.pop()
                                        _stk2.append(_a40 >> _b52)
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 == 32:
                                    _stk2.append(-_stk2.pop())
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 < 48:
                                if _op75 < 34:
                                    if _op75 == 33:
                                        _stk2.append(~_stk2.pop())
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 == 34:
                                    _stk2.append(not _stk2.pop())
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 < 49:
                                if _op75 == 48:
                                    _b52 = _stk2.pop()
                                    _a40 = _stk2.pop()
                                    _stk2.append(_a40 == _b52)
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 == 49:
                                _b52 = _stk2.pop()
                                _a40 = _stk2.pop()
                                _stk2.append(_a40 != _b52)
                                _pc2 += 1
                            else:
                                _pc2 += 1
                        elif _op75 < 54:
                            if _op75 < 52:
                                if _op75 < 51:
                                    if _op75 == 50:
                                        _b52 = _stk2.pop()
                                        _a40 = _stk2.pop()
                                        _stk2.append(_a40 < _b52)
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 == 51:
                                    _b52 = _stk2.pop()
                                    _a40 = _stk2.pop()
                                    _stk2.append(_a40 > _b52)
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 < 53:
                                if _op75 == 52:
                                    _b52 = _stk2.pop()
                                    _a40 = _stk2.pop()
                                    _stk2.append(_a40 <= _b52)
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 == 53:
                                _b52 = _stk2.pop()
                                _a40 = _stk2.pop()
                                _stk2.append(_a40 >= _b52)
                                _pc2 += 1
                            else:
                                _pc2 += 1
                        elif _op75 < 56:
                            if _op75 < 55:
                                if _op75 == 54:
                                    _b52 = _stk2.pop()
                                    _a40 = _stk2.pop()
                                    _stk2.append(_a40 is _b52)
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 == 55:
                                _b52 = _stk2.pop()
                                _a40 = _stk2.pop()
                                _stk2.append(_a40 is not _b52)
                                _pc2 += 1
                            else:
                                _pc2 += 1
                        elif _op75 < 64:
                            if _op75 == 56:
                                _b52 = _stk2.pop()
                                _a40 = _stk2.pop()
                                _stk2.append(_a40 in _b52)
                                _pc2 += 1
                            else:
                                _pc2 += 1
                        elif _op75 < 65:
                            if _op75 == 64:
                                _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                            else:
                                _pc2 += 1
                        elif _op75 == 65:
                            _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if _stk2.pop() else _pc2 + 3
                        else:
                            _pc2 += 1
                    elif _op75 < 121:
                        if _op75 < 87:
                            if _op75 < 83:
                                if _op75 < 81:
                                    if _op75 < 80:
                                        if _op75 == 66:
                                            _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8 if not _stk2.pop() else _pc2 + 3
                                        else:
                                            _pc2 += 1
                                    elif _op75 == 80:
                                        _tmp18 = _c2[_pc2 + 1]
                                        if _tmp18:
                                            _val44 = _stk2[-_tmp18:]
                                            del _stk2[-_tmp18:]
                                        else:
                                            _val44 = []
                                        _stk2.append(_stk2.pop()(*_val44))
                                        _pc2 += 2
                                    else:
                                        _pc2 += 1
                                elif _op75 < 82:
                                    if _op75 == 81:
                                        _stk2.append(getattr(_stk2.pop(), _names88[_c2[_pc2 + 1]]))
                                        _pc2 += 2
                                    else:
                                        _pc2 += 1
                                elif _op75 == 82:
                                    _val44 = _stk2.pop()
                                    setattr(_stk2.pop(), _names88[_c2[_pc2 + 1]], _val44)
                                    _pc2 += 2
                                else:
                                    _pc2 += 1
                            elif _op75 < 85:
                                if _op75 < 84:
                                    if _op75 == 83:
                                        _tmp18 = _c2[_pc2 + 2]
                                        _val44 = [_stk2.pop() for _ in range(_tmp18)][::-1]
                                        _stk2.append(getattr(_stk2.pop(), _names88[_c2[_pc2 + 1]])(*_val44))
                                        _pc2 += 3
                                    else:
                                        _pc2 += 1
                                elif _op75 == 84:
                                    _tmp18 = _c2[_pc2 + 1]
                                    if _tmp18:
                                        _val44 = _stk2[-_tmp18:]
                                        del _stk2[-_tmp18:]
                                    else:
                                        _val44 = []
                                    _stk2.append(_val44)
                                    _pc2 += 2
                                else:
                                    _pc2 += 1
                            elif _op75 < 86:
                                if _op75 == 85:
                                    _tmp18 = _c2[_pc2 + 1]
                                    if _tmp18:
                                        _val44 = tuple(_stk2[-_tmp18:])
                                        del _stk2[-_tmp18:]
                                    else:
                                        _val44 = ()
                                    _stk2.append(_val44)
                                    _pc2 += 2
                                else:
                                    _pc2 += 1
                            elif _op75 == 86:
                                _b52 = _stk2.pop()
                                _a40 = _stk2.pop()
                                _stk2.append(_a40[_b52])
                                _pc2 += 1
                            else:
                                _pc2 += 1
                        elif _op75 < 96:
                            if _op75 < 89:
                                if _op75 < 88:
                                    if _op75 == 87:
                                        _b52 = _stk2.pop()
                                        _a40 = _stk2.pop()
                                        _val44 = _stk2.pop()
                                        _a40[_b52] = _val44
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 == 88:
                                    _val44 = list(_stk2.pop())
                                    if len(_val44) != _c2[_pc2 + 1]:
                                        raise ValueError('unpack mismatch')
                                    _stk2.extend(reversed(_val44))
                                    _pc2 += 2
                                else:
                                    _pc2 += 1
                            elif _op75 < 90:
                                if _op75 == 89:
                                    _tmp18 = _c2[_pc2 + 1]
                                    _val44 = {}
                                    _q189 = [(_stk2.pop(), _stk2.pop()) for _ in range(_tmp18)]
                                    for _q261, _q350 in reversed(_q189):
                                        _val44[_q350] = _q261
                                    _stk2.append(_val44)
                                    _pc2 += 2
                                else:
                                    _pc2 += 1
                            elif _op75 == 90:
                                _b52 = _stk2.pop()
                                _a40 = _stk2.pop()
                                _stk2.append(slice(_a40, _b52))
                                _pc2 += 1
                            else:
                                _pc2 += 1
                        elif _op75 < 112:
                            if _op75 < 97:
                                if _op75 == 96:
                                    _stk2.append(iter(_stk2.pop()))
                                    _pc2 += 1
                                else:
                                    _pc2 += 1
                            elif _op75 == 97:
                                _val44 = next(_stk2[-1], _sent41)
                                if _val44 is _sent41:
                                    _stk2.pop()
                                    _pc2 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                                else:
                                    _stk2.append(_val44)
                                    _pc2 += 3
                            else:
                                _pc2 += 1
                        elif _op75 < 120:
                            if _op75 == 112:
                                return _stk2.pop()
                            else:
                                _pc2 += 1
                        elif _op75 == 120:
                            _eh2.append(_c2[_pc2 + 1] | _c2[_pc2 + 2] << 8)
                            _pc2 += 3
                        else:
                            _pc2 += 1
                    elif _op75 < 133:
                        if _op75 < 129:
                            if _op75 < 123:
                                if _op75 < 122:
                                    if _op75 == 121:
                                        _eh2.pop()
                                        _pc2 += 1
                                    else:
                                        _pc2 += 1
                                elif _op75 == 122:
                                    _tmp18 = _c2[_pc2 + 1] | _c2[_pc2 + 2] << 8
                                    _c2[_tmp18] ^= _c2[_pc2 + 3] ^ _mb2
                                    _pc2 += 4
                                else:
                                    _pc2 += 1
                            elif _op75 < 128:
                                if _op75 == 123:
                                    raise _stk2.pop()
                                else:
                                    _pc2 += 1
                            elif _op75 == 128:
                                _tmp18 = _loc44[_c2[_pc2 + 2]]
                                if _tmp18 is _unb13:
                                    raise UnboundLocalError('cannot access local variable')
                                _regs2[_c2[_pc2 + 1]] = _tmp18
                                _pc2 += 3
                            else:
                                _pc2 += 1
                        elif _op75 < 131:
                            if _op75 < 130:
                                if _op75 == 129:
                                    _loc44[_c2[_pc2 + 2]] = _regs2[_c2[_pc2 + 1]]
                                    _pc2 += 3
                                else:
                                    _pc2 += 1
                            elif _op75 == 130:
                                _stk2.append(_regs2[_c2[_pc2 + 1]])
                                _pc2 += 2
                            else:
                                _pc2 += 1
                        elif _op75 < 132:
                            if _op75 == 131:
                                _regs2[_c2[_pc2 + 1]] = _stk2.pop()
                                _pc2 += 2
                            else:
                                _pc2 += 1
                        elif _op75 == 132:
                            _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 2]]
                            _pc2 += 3
                        else:
                            _pc2 += 1
                    elif _op75 < 148:
                        if _op75 < 144:
                            if _op75 < 134:
                                if _op75 == 133:
                                    _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] + _regs2[_c2[_pc2 + 2]]
                                    _pc2 += 3
                                else:
                                    _pc2 += 1
                            elif _op75 == 134:
                                _regs2[_c2[_pc2 + 1]] = _regs2[_c2[_pc2 + 1]] - _regs2[_c2[_pc2 + 2]]
                                _pc2 += 3
                            else:
                                _pc2 += 1
                        elif _op75 < 145:
                            if _op75 == 144:
                                _shared88[_c2[_pc2 + 1]].append(_stk2.pop())
                                _pc2 += 2
                            else:
                                _pc2 += 1
                        elif _op75 == 145:
                            _stk2.append(_shared88[_c2[_pc2 + 1]].pop())
                            _pc2 += 2
                        else:
                            _pc2 += 1
                    elif _op75 < 161:
                        if _op75 < 160:
                            if _op75 == 148:
                                _pc2 += 1
                                break
                            else:
                                _pc2 += 1
                        elif _op75 == 160:
                            _loc44[_c2[_pc2 + 2]] = _consts55[_c2[_pc2 + 1]]
                            _pc2 += 3
                        else:
                            _pc2 += 1
                    elif _op75 < 254:
                        if _op75 == 161:
                            _stk2.append(_stk2[-1])
                            _loc44[_c2[_pc2 + 1]] = _stk2.pop()
                            _pc2 += 2
                        else:
                            _pc2 += 1
                    elif _op75 < 255:
                        if _op75 == 254:
                            _pc2 += 1
                        else:
                            _pc2 += 1
                    elif _op75 == 255:
                        return _stk2[-1] if _stk2 else None
                    else:
                        _pc2 += 1
                except Exception as _exc:
                    if _eh2:
                        _pc2 = _eh2.pop()
                        _stk2.append(_exc)
                    else:
                        raise
        if len(_loc44) != 1:
            return None
        _si67 += 1
    if _si67 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def rnd(val):
    return _vm667035324(val)

def _xn368444553(_cs60):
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
    _r26 = (((_cs60[1] * 5 & 18446744073709551615) << 7 | (_cs60[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp59 = _cs60[1] << 17 & 18446744073709551615
    _cs60[2] ^= _cs60[0]
    _cs60[3] ^= _cs60[1]
    _cs60[1] ^= _cs60[2]
    _cs60[0] ^= _cs60[3]
    _cs60[2] ^= _tmp59
    _cs60[3] = (_cs60[3] << 45 | _cs60[3] >> 19) & 18446744073709551615
    return _r26

def _xd368444553(_v043, _v150, _k26):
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
    _delta43 = 2654435769
    _s58 = _delta43 * 32 & 4294967295
    for _ in range(32):
        _v150 = _v150 - ((_v043 << 4 ^ _v043 >> 5) + _v043 ^ _s58 + _k26[_s58 >> 11 & 3]) & 4294967295
        _s58 = _s58 - _delta43 & 4294967295
        _v043 = _v043 - ((_v150 << 4 ^ _v150 >> 5) + _v150 ^ _s58 + _k26[_s58 & 3]) & 4294967295
    return (_v043, _v150)
_ub368444553 = __b0__['object']()

def _cser368444553(_c):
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
            _add(_cser368444553(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init368444553():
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
    _c0 = bytearray()
    _ek0 = (847458237, 2758978055, 640134317, 519711419)
    _ed0 = [83, 88, 112, 81, 114, 120, 126, 215, 17, 150, 92, 169, 187, 243, 129, 164, 3, 73, 188, 210, 239, 169, 185, 217, 178, 240, 20, 2, 243, 241, 83, 133, 54, 23, 21, 130, 137, 96, 214, 150, 254, 66, 158, 223, 140, 182, 176, 203, 207, 13, 234, 18, 166, 116, 27, 72, 143, 112, 236, 99, 255, 243, 80, 230, 68, 10, 42, 47, 156, 37, 196, 200, 33, 131, 113, 201, 222, 68, 67, 61, 86, 128, 155, 229, 32, 50, 95, 161, 196, 127, 105, 2, 255, 149, 138, 135, 247, 10, 243, 197, 212, 154, 177, 58]
    for _bi76 in range(0, len(_ed0), 8):
        _v043 = _ed0[_bi76] << 24 | _ed0[_bi76 + 1] << 16 | _ed0[_bi76 + 2] << 8 | _ed0[_bi76 + 3]
        _v150 = _ed0[_bi76 + 4] << 24 | _ed0[_bi76 + 5] << 16 | _ed0[_bi76 + 6] << 8 | _ed0[_bi76 + 7]
        _v043, _v150 = _xd368444553(_v043, _v150, _ek0)
        _c0.extend([_v043 >> 24 & 255, _v043 >> 16 & 255, _v043 >> 8 & 255, _v043 & 255, _v150 >> 24 & 255, _v150 >> 16 & 255, _v150 >> 8 & 255, _v150 & 255])
    _c0 = _c0[:102]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 68), (7, 72), (11, 77), (15, 98)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise RuntimeError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'\xc2\x82B(\xec\x9b\x07\x12\x1fB\x15\x8c<\xdd.a\x0e\xffB\x8eb\xe5\xc7\xa8\x89\x85|}\x1eY\xb3\xdb', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'm\xfd\xc8\x8al\x9e\x17\xe2k\xa3\xa1\xa2(\xbaQAi\xdd\xf6\xec$\x18\xbf\x8e\x98\xe8\xdc\x06\xc4\x9b\xdf\xd8'):
        raise RuntimeError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [2917887416827309686, 7180495951360493487, 2651450663734683526, 2928455325362640719]]
    for _bi76 in range(len(_c0)):
        _c0[_bi76] ^= _xn368444553(_cs0) & 255
    _c1 = bytearray()
    _ek1 = (523401844, 3121606839, 3370289514, 2461488688)
    _ed1 = [199, 166, 49, 209, 176, 64, 33, 22, 153, 160, 213, 152, 163, 180, 139, 166]
    for _bi76 in range(0, len(_ed1), 8):
        _v043 = _ed1[_bi76] << 24 | _ed1[_bi76 + 1] << 16 | _ed1[_bi76 + 2] << 8 | _ed1[_bi76 + 3]
        _v150 = _ed1[_bi76 + 4] << 24 | _ed1[_bi76 + 5] << 16 | _ed1[_bi76 + 6] << 8 | _ed1[_bi76 + 7]
        _v043, _v150 = _xd368444553(_v043, _v150, _ek1)
        _c1.extend([_v043 >> 24 & 255, _v043 >> 16 & 255, _v043 >> 8 & 255, _v043 & 255, _v150 >> 24 & 255, _v150 >> 16 & 255, _v150 >> 8 & 255, _v150 & 255])
    _ot0 = [227, 87, 44, 29, 45, 81, 80, 88, 137, 195, 154, 210, 34, 89, 173, 113, 221, 244, 228, 68, 79, 216, 237, 15, 235, 121, 229, 117, 169, 62, 213, 188, 94, 55, 239, 20, 219, 38, 240, 84, 253, 251, 226, 126, 222, 144, 99, 225, 191, 56, 95, 194, 24, 255, 61, 161, 254, 192, 203, 186, 64, 208, 83, 112, 178, 204, 46, 164, 212, 211, 236, 246, 220, 124, 148, 28, 242, 90, 33, 11, 60, 71, 125, 250, 215, 4, 39, 166, 8, 41, 69, 182, 142, 5, 123, 233, 35, 199, 108, 170, 118, 27, 217, 59, 74, 67, 58, 131, 231, 75, 214, 196, 13, 25, 97, 119, 48, 223, 198, 163, 149, 42, 101, 197, 47, 150, 2, 57, 96, 158, 105, 109, 10, 23, 70, 175, 138, 209, 63, 85, 12, 36, 51, 152, 206, 120, 133, 128, 185, 200, 147, 139, 50, 201, 224, 167, 143, 73, 9, 100, 190, 245, 7, 52, 157, 19, 72, 155, 31, 247, 136, 111, 78, 193, 127, 151, 176, 146, 115, 65, 159, 107, 187, 14, 132, 129, 82, 165, 49, 172, 0, 6, 234, 207, 249, 77, 183, 1, 30, 40, 160, 102, 66, 248, 122, 230, 98, 32, 181, 76, 243, 202, 37, 179, 18, 232, 91, 145, 43, 174, 252, 205, 104, 16, 21, 17, 180, 86, 177, 134, 218, 238, 184, 171, 110, 103, 135, 130, 153, 141, 116, 114, 26, 53, 106, 189, 162, 93, 22, 3, 156, 92, 241, 54, 168, 140]
    _hm0 = [(16, '_hf0_0'), (96, '_hf0_1'), (32, '_hf0_2'), (145, '_hf0_3'), (144, '_hf0_4')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'\xd1\xe4\xed\x15\xed\x95\xce\x0f#\r\x87~\x94\xdb\xffA'[j % 16] for j, b in enumerate([181, 129, 139, 53, 178, 253, 168, 63, 124, 61, 175, 13, 184, 183, 211, 34, 253, 138, 193, 114, 193, 241, 226, 127, 15, 127, 171, 22, 184, 185, 211, 52, 248, 222, 231, 53, 143, 168, 189, 33, 83, 98, 247, 86, 189, 224, 158, 124, 162, 202, 157, 122, 157, 189, 231, 52, 80, 35, 230, 14, 228, 190, 145, 37, 249, 133, 198, 119, 196, 174, 188, 106, 87, 120, 245, 16, 180, 171, 212, 112, 219, 128, 136, 115, 205, 202, 166, 105, 19, 82, 182, 86, 231, 247, 147, 109, 178, 200, 131, 57, 138, 185, 170, 35, 83, 33, 245, 82, 252, 247, 157, 109, 164, 205, 215, 31, 205, 230, 224, 110, 83, 125, 226, 16, 240, 243, 150, 53, 180, 150, 197, 102, 195, 229, 161, 127, 11, 36, 174, 87, 175, 169, 154, 53, 164, 150, 131, 53, 157, 190, 255, 5, 71, 104, 225, 94, 203, 179, 153, 113, 142, 214, 197, 102, 193, 249, 226, 108, 15, 99, 171, 25, 184, 191, 211, 49, 253, 150, 193, 125, 193, 247, 226, 122, 10, 55, 141, 94, 231, 245, 158, 49, 161, 129, 131, 113, 197, 184, 189, 33, 83, 98, 247, 86, 189, 242, 196, 51, 180, 144, 152, 103, 131, 181, 190, 36, 18, 7, 227, 27, 242, 251, 160, 41, 183, 212, 178, 38, 197, 230, 226, 99, 15, 110, 171, 16, 184, 188, 211, 37, 253, 148, 193, 103, 193, 253, 226, 109, 15, 120, 174, 68, 158, 251, 140, 111, 176, 148, 157, 112, 131, 241, 230, 103, 120, 105, 220, 14, 191, 234, 162, 28, 255, 148, 130, 101, 197, 188, 231, 52, 81, 104, 243, 11, 230, 181, 223, 49, 250, 214, 231, 113, 136, 243, 238, 80, 75, 107, 183, 33, 160, 243, 140, 109, 189, 200, 142, 57, 131, 185, 169, 35, 71, 33, 247, 82, 230, 247, 151, 109, 179, 200, 152, 60, 215, 159, 238, 103, 120, 105, 220, 14, 191, 234, 162, 28, 255, 133, 157, 101, 136, 251, 170, 39, 80, 35, 247, 17, 228, 243, 214, 104, 234, 150, 136, 97, 152, 231, 160, 47, 83, 38, 181, 116])))
    _consts36 = [0, 6894941, 5764, 5763]
    _names52 = ['poly_mul', 'rnd', 'N', 'range', 'Q']
    _h = __b0__['__import__']('hmac').new(b'\x1f\xb4\xd3f\xd9#\x88%\x80Z1M\x1eh\xdb\x16\x1b.\xf0\xbd2\xa0\x14@\x10\xe2A\xca\xe4\x0c\x8a.', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts36).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names52).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser368444553(_vm368444553.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'm\xf8\x98\x8c\xf9\x06]}\xd98\xf5\xb5Y\xe7\x83"\xe6\x992\xce\xe4\xefIN+h\xac\xbaZ\xbaNE'):
        raise RuntimeError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {16: _ns0['_hf0_0'], 96: _ns0['_hf0_1'], 32: _ns0['_hf0_2'], 145: _ns0['_hf0_3'], 144: _ns0['_hf0_4']}
    return ([bytes(_c0)], [_ot0], [_dh0], _consts36, _names52, [_mb0])
_vcf368444553 = [None]

def _vm368444553(*_a20):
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
    _sent99 = object()
    _unb78 = _ub368444553
    if _vcf368444553[0] is None:
        _vcf368444553[0] = _init368444553()
    _cb, _ots, _dhs, _consts36, _names52, _mbs = _vcf368444553[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _shared93 = [[] for _ in range(1)]
    _loc81 = list(_a20[:2]) + [_unb78] * 4
    _gl53 = __b0__['globals']()
    _bi76 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _segs = [(0, 7)]
    _si41 = 0
    for _seg_vm71, _seg_n23 in _segs:
        if _seg_vm71 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op24 = _ot0[_c0[_pc0] & 255]
                    if _op24 in _dh0:
                        _pc0 = _dh0[_op24](_stk0, _loc81, _consts36, _names52, _gl53, _c0, _pc0, _regs0, _shared93, _bi76, _unb78)
                        continue
                    if _op24 < 65:
                        if _op24 < 24:
                            if _op24 < 8:
                                if _op24 < 4:
                                    if _op24 < 2:
                                        if _op24 == 1:
                                            _stk0.append(_consts36[_c0[_pc0 + 1]])
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op24 < 3:
                                        if _op24 == 2:
                                            _tmp59 = _loc81[_c0[_pc0 + 1]]
                                            if _tmp59 is _unb78:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk0.append(_tmp59)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op24 == 3:
                                        _loc81[_c0[_pc0 + 1]] = _stk0.pop()
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op24 < 6:
                                    if _op24 < 5:
                                        if _op24 == 4:
                                            _tmp59 = _names52[_c0[_pc0 + 1]]
                                            if _tmp59 in _gl53:
                                                _stk0.append(_gl53[_tmp59])
                                            elif _tmp59 in _bi76:
                                                _stk0.append(_bi76[_tmp59])
                                            else:
                                                raise NameError("name '%s' is not defined" % _tmp59)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op24 == 5:
                                        _gl53[_names52[_c0[_pc0 + 1]]] = _stk0.pop()
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op24 < 7:
                                    if _op24 == 6:
                                        _stk0.append(_stk0[-1])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op24 == 7:
                                    _stk0.pop()
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 < 20:
                                if _op24 < 18:
                                    if _op24 < 17:
                                        if _op24 == 8:
                                            _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op24 == 17:
                                        _b48 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 - _b48)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op24 < 19:
                                    if _op24 == 18:
                                        _b48 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 * _b48)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op24 == 19:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 % _b48)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 < 22:
                                if _op24 < 21:
                                    if _op24 == 20:
                                        _b48 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 // _b48)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op24 == 21:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 ** _b48)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 < 23:
                                if _op24 == 22:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 ^ _b48)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 == 23:
                                _b48 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(_a20 & _b48)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op24 < 50:
                            if _op24 < 33:
                                if _op24 < 25:
                                    if _op24 == 24:
                                        _b48 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 | _b48)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op24 < 26:
                                    if _op24 == 25:
                                        _b48 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 << _b48)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op24 == 26:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 >> _b48)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 < 48:
                                if _op24 < 34:
                                    if _op24 == 33:
                                        _stk0.append(~_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op24 == 34:
                                    _stk0.append(not _stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 < 49:
                                if _op24 == 48:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 == _b48)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 == 49:
                                _b48 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(_a20 != _b48)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op24 < 54:
                            if _op24 < 52:
                                if _op24 < 51:
                                    if _op24 == 50:
                                        _b48 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 < _b48)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op24 == 51:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 > _b48)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 < 53:
                                if _op24 == 52:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 <= _b48)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 == 53:
                                _b48 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(_a20 >= _b48)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op24 < 56:
                            if _op24 < 55:
                                if _op24 == 54:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 is _b48)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 == 55:
                                _b48 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(_a20 is not _b48)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op24 < 64:
                            if _op24 == 56:
                                _b48 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(_a20 in _b48)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op24 == 64:
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        else:
                            _pc0 += 1
                    elif _op24 < 120:
                        if _op24 < 85:
                            if _op24 < 81:
                                if _op24 < 66:
                                    if _op24 == 65:
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                                    else:
                                        _pc0 += 1
                                elif _op24 < 80:
                                    if _op24 == 66:
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                                    else:
                                        _pc0 += 1
                                elif _op24 == 80:
                                    _tmp59 = _c0[_pc0 + 1]
                                    if _tmp59:
                                        _val14 = _stk0[-_tmp59:]
                                        del _stk0[-_tmp59:]
                                    else:
                                        _val14 = []
                                    _stk0.append(_stk0.pop()(*_val14))
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op24 < 83:
                                if _op24 < 82:
                                    if _op24 == 81:
                                        _stk0.append(getattr(_stk0.pop(), _names52[_c0[_pc0 + 1]]))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op24 == 82:
                                    _val14 = _stk0.pop()
                                    setattr(_stk0.pop(), _names52[_c0[_pc0 + 1]], _val14)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op24 < 84:
                                if _op24 == 83:
                                    _tmp59 = _c0[_pc0 + 2]
                                    _val14 = [_stk0.pop() for _ in range(_tmp59)][::-1]
                                    _stk0.append(getattr(_stk0.pop(), _names52[_c0[_pc0 + 1]])(*_val14))
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op24 == 84:
                                _tmp59 = _c0[_pc0 + 1]
                                if _tmp59:
                                    _val14 = _stk0[-_tmp59:]
                                    del _stk0[-_tmp59:]
                                else:
                                    _val14 = []
                                _stk0.append(_val14)
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op24 < 89:
                            if _op24 < 87:
                                if _op24 < 86:
                                    if _op24 == 85:
                                        _tmp59 = _c0[_pc0 + 1]
                                        if _tmp59:
                                            _val14 = tuple(_stk0[-_tmp59:])
                                            del _stk0[-_tmp59:]
                                        else:
                                            _val14 = ()
                                        _stk0.append(_val14)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op24 == 86:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20[_b48])
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 < 88:
                                if _op24 == 87:
                                    _b48 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _val14 = _stk0.pop()
                                    _a20[_b48] = _val14
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 == 88:
                                _val14 = list(_stk0.pop())
                                if len(_val14) != _c0[_pc0 + 1]:
                                    raise ValueError('unpack mismatch')
                                _stk0.extend(reversed(_val14))
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op24 < 97:
                            if _op24 < 90:
                                if _op24 == 89:
                                    _tmp59 = _c0[_pc0 + 1]
                                    _val14 = {}
                                    _q113 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp59)]
                                    for _q247, _q330 in reversed(_q113):
                                        _val14[_q330] = _q247
                                    _stk0.append(_val14)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op24 == 90:
                                _b48 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(slice(_a20, _b48))
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op24 < 112:
                            if _op24 == 97:
                                _val14 = next(_stk0[-1], _sent99)
                                if _val14 is _sent99:
                                    _stk0.pop()
                                    _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                else:
                                    _stk0.append(_val14)
                                    _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op24 == 112:
                            return _stk0.pop()
                        else:
                            _pc0 += 1
                    elif _op24 < 132:
                        if _op24 < 128:
                            if _op24 < 122:
                                if _op24 < 121:
                                    if _op24 == 120:
                                        _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                                        _pc0 += 3
                                    else:
                                        _pc0 += 1
                                elif _op24 == 121:
                                    _eh0.pop()
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op24 < 123:
                                if _op24 == 122:
                                    _tmp59 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                    _c0[_tmp59] ^= _c0[_pc0 + 3] ^ _mb0
                                    _pc0 += 4
                                else:
                                    _pc0 += 1
                            elif _op24 == 123:
                                raise _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op24 < 130:
                            if _op24 < 129:
                                if _op24 == 128:
                                    _tmp59 = _loc81[_c0[_pc0 + 2]]
                                    if _tmp59 is _unb78:
                                        raise UnboundLocalError('cannot access local variable')
                                    _regs0[_c0[_pc0 + 1]] = _tmp59
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op24 == 129:
                                _loc81[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op24 < 131:
                            if _op24 == 130:
                                _stk0.append(_regs0[_c0[_pc0 + 1]])
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op24 == 131:
                            _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op24 < 160:
                        if _op24 < 134:
                            if _op24 < 133:
                                if _op24 == 132:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op24 == 133:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op24 < 148:
                            if _op24 == 134:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op24 == 148:
                            _pc0 += 1
                            break
                        else:
                            _pc0 += 1
                    elif _op24 < 254:
                        if _op24 < 161:
                            if _op24 == 160:
                                _stk0.append(_stk0[-1])
                                _loc81[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op24 == 161:
                            _loc81[_c0[_pc0 + 2]] = _consts36[_c0[_pc0 + 1]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op24 < 255:
                        if _op24 == 254:
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op24 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        if len(_loc81) != 6:
            return None
        _si41 += 1
    if _si41 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def leap_round(state, a):
    return _vm368444553(state, a)

def _xn511690004(_cs43):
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
    _r98 = (((_cs43[1] * 5 & 18446744073709551615) << 7 | (_cs43[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp91 = _cs43[1] << 17 & 18446744073709551615
    _cs43[2] ^= _cs43[0]
    _cs43[3] ^= _cs43[1]
    _cs43[1] ^= _cs43[2]
    _cs43[0] ^= _cs43[3]
    _cs43[2] ^= _tmp91
    _cs43[3] = (_cs43[3] << 45 | _cs43[3] >> 19) & 18446744073709551615
    return _r98

def _xd511690004(_v053, _v159, _k68):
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
    _delta24 = 2654435769
    _s71 = _delta24 * 32 & 4294967295
    for _ in range(32):
        _v159 = _v159 - ((_v053 << 4 ^ _v053 >> 5) + _v053 ^ _s71 + _k68[_s71 >> 11 & 3]) & 4294967295
        _s71 = _s71 - _delta24 & 4294967295
        _v053 = _v053 - ((_v159 << 4 ^ _v159 >> 5) + _v159 ^ _s71 + _k68[_s71 & 3]) & 4294967295
    return (_v053, _v159)
_ub511690004 = __b0__['object']()

def _cser511690004(_c):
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
            _add(_cser511690004(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init511690004():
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
    _c1 = bytearray()
    _ek1 = (12867764, 1811957492, 3977307832, 2916574202)
    _ed1 = [117, 13, 52, 129, 79, 245, 50, 204]
    for _bi61 in range(0, len(_ed1), 8):
        _v053 = _ed1[_bi61] << 24 | _ed1[_bi61 + 1] << 16 | _ed1[_bi61 + 2] << 8 | _ed1[_bi61 + 3]
        _v159 = _ed1[_bi61 + 4] << 24 | _ed1[_bi61 + 5] << 16 | _ed1[_bi61 + 6] << 8 | _ed1[_bi61 + 7]
        _v053, _v159 = _xd511690004(_v053, _v159, _ek1)
        _c1.extend([_v053 >> 24 & 255, _v053 >> 16 & 255, _v053 >> 8 & 255, _v053 & 255, _v159 >> 24 & 255, _v159 >> 16 & 255, _v159 >> 8 & 255, _v159 & 255])
    _c0 = bytearray()
    _ek0 = (3089644005, 3522201108, 3294410310, 3375671189)
    _ed0 = [135, 20, 84, 118, 236, 8, 63, 114, 153, 136, 171, 0, 66, 175, 84, 196, 45, 109, 29, 79, 192, 17, 50, 12, 184, 164, 221, 38, 30, 4, 98, 144, 7, 136, 75, 90, 100, 86, 26, 209, 137, 103, 9, 203, 117, 53, 165, 17, 68, 172, 223, 84, 3, 202, 250, 181, 207, 242, 222, 168, 227, 91, 255, 65, 110, 178, 211, 96, 190, 124, 55, 222, 126, 30, 197, 87, 139, 110, 68, 243, 5, 181, 211, 237, 78, 234, 185, 8]
    for _bi61 in range(0, len(_ed0), 8):
        _v053 = _ed0[_bi61] << 24 | _ed0[_bi61 + 1] << 16 | _ed0[_bi61 + 2] << 8 | _ed0[_bi61 + 3]
        _v159 = _ed0[_bi61 + 4] << 24 | _ed0[_bi61 + 5] << 16 | _ed0[_bi61 + 6] << 8 | _ed0[_bi61 + 7]
        _v053, _v159 = _xd511690004(_v053, _v159, _ek0)
        _c0.extend([_v053 >> 24 & 255, _v053 >> 16 & 255, _v053 >> 8 & 255, _v053 & 255, _v159 >> 24 & 255, _v159 >> 16 & 255, _v159 >> 8 & 255, _v159 & 255])
    _c0 = _c0[:85]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 53), (7, 54), (11, 75)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise RuntimeError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'6h\x85"(%oX\xdd\x0b\xbc\xf9\x91pf\xfcx\xd9\xe7\xbb`\xf6%\x83\xd0g\x04\xc2\xf9\'\xce\xd9', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'\xd21\xf9Gy\xedU+\x13}{\xbc\xec\xd0\xe3\x8c\x1dZ\x91\xe6\x0c\x98\x81\xba\x91E]]\x8fd\x82\x87'):
        raise RuntimeError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [18167533920098094254, 6394830577393452752, 553475932354038430, 2480892935339018217]]
    for _bi61 in range(len(_c0)):
        _c0[_bi61] ^= _xn511690004(_cs0) & 255
    _ot0 = [188, 99, 187, 169, 55, 184, 5, 218, 65, 143, 94, 37, 8, 160, 240, 35, 74, 108, 71, 105, 47, 221, 190, 251, 73, 32, 27, 223, 230, 200, 142, 237, 252, 36, 124, 26, 235, 44, 110, 141, 250, 60, 137, 134, 6, 131, 82, 219, 199, 38, 254, 22, 85, 83, 106, 86, 138, 127, 196, 234, 159, 166, 95, 10, 197, 81, 28, 144, 244, 50, 0, 93, 232, 9, 122, 103, 111, 216, 146, 39, 107, 229, 88, 165, 120, 13, 151, 172, 45, 220, 158, 31, 175, 241, 206, 255, 204, 249, 24, 117, 191, 12, 183, 64, 209, 48, 3, 202, 14, 210, 174, 211, 224, 84, 116, 109, 207, 236, 126, 114, 205, 90, 247, 239, 179, 163, 96, 233, 97, 68, 17, 242, 119, 53, 51, 61, 149, 7, 171, 135, 75, 185, 34, 178, 147, 228, 180, 123, 226, 21, 79, 57, 87, 20, 167, 30, 162, 77, 63, 40, 189, 78, 49, 212, 243, 245, 29, 104, 198, 153, 186, 69, 222, 181, 156, 125, 112, 52, 248, 18, 217, 66, 150, 161, 177, 157, 72, 92, 139, 193, 42, 62, 208, 214, 98, 225, 58, 19, 15, 43, 41, 168, 54, 213, 100, 148, 164, 140, 56, 118, 46, 132, 4, 145, 67, 59, 128, 102, 89, 70, 76, 152, 11, 80, 129, 113, 176, 231, 2, 23, 238, 253, 173, 195, 192, 215, 194, 133, 16, 25, 91, 203, 121, 154, 101, 115, 136, 227, 130, 33, 182, 1, 246, 170, 201, 155]
    _hm0 = [(16, '_hf0_0'), (84, '_hf0_1'), (50, '_hf0_2'), (96, '_hf0_3'), (134, '_hf0_4')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'\xcf\xcc\xb5\xdc\r\xca7\xae\xa5\x17\xded \xacsL'[j % 16] for j, b in enumerate([171, 169, 211, 252, 82, 162, 81, 158, 250, 39, 246, 23, 12, 192, 95, 47, 227, 162, 153, 187, 33, 174, 27, 222, 137, 101, 242, 12, 12, 206, 95, 57, 230, 246, 191, 252, 111, 247, 68, 128, 213, 120, 174, 76, 9, 151, 18, 113, 188, 226, 197, 179, 125, 226, 30, 149, 214, 57, 191, 20, 80, 201, 29, 40, 231, 173, 158, 190, 36, 241, 69, 203, 209, 98, 172, 10, 0, 220, 88, 125, 197, 168, 208, 186, 45, 149, 95, 200, 149, 72, 239, 76, 83, 128, 31, 96, 172, 224, 219, 240, 106, 230, 83, 130, 213, 59, 172, 72, 72, 128, 17, 96, 186, 229, 143, 214, 45, 190, 10, 202, 254, 103, 245, 85, 125, 166, 83, 37, 169, 236, 193, 230, 123, 247, 68, 245, 136, 99, 228, 57, 27, 200, 22, 32, 239, 191, 238, 241, 121, 240, 106, 164, 133, 114, 178, 23, 69, 150, 5, 113, 148, 145, 191, 252, 126, 228, 86, 222, 213, 114, 176, 0, 8, 218, 90, 119, 189, 169, 193, 169, 127, 164, 23, 222, 142, 37, 212, 0, 69, 202, 83, 19, 167, 170, 133, 131, 63, 226, 68, 130, 201, 59, 189, 72, 78, 128, 20, 96, 171, 224, 197, 240, 127, 230, 95, 130, 199, 59, 171, 77, 26, 166, 83, 46, 242, 191, 155, 172, 98, 186, 31, 135, 158, 118, 227, 23, 14, 220, 28, 60, 231, 229, 142, 175, 35, 171, 71, 222, 192, 121, 186, 76, 65, 144, 17, 101, 244, 190, 208, 168, 120, 184, 89, 142, 213, 60, 239, 110, 68, 201, 21, 108, 144, 164, 211, 236, 82, 249, 31, 221, 137, 123, 242, 7, 12, 194, 95, 43, 227, 168, 153, 172, 33, 184, 27, 198, 137, 117, 242, 17, 9, 150, 121, 108, 188, 226, 212, 172, 125, 175, 89, 202, 141, 126, 170, 1, 82, 132, 0, 98, 191, 163, 197, 244, 36, 227, 30, 149, 215, 114, 170, 17, 82, 194, 83, 60, 228, 253, 191, 184, 104, 172, 23, 241, 205, 113, 238, 59, 20, 132, 0, 96, 163, 224, 214, 240, 99, 230, 80, 130, 193, 59, 174, 72, 82, 128, 27, 96, 173, 224, 192, 245, 55, 192, 23, 220, 254, 115, 133, 20, 11, 157, 46, 17, 242, 190, 238, 184, 86, 186, 28, 159, 248, 74, 243, 22, 123, 200, 40, 60, 228, 254, 232, 129, 54, 184, 82, 218, 208, 101, 176, 68, 80, 135, 64, 70])))
    _consts26 = [0, 13871403, 3732847132, 1103522035, 6790, 19852, 7507, 5946223, 5946215, 3073633, 4291893662]
    _names85 = ['N', 'range', 'Q']
    _h = __b0__['__import__']('hmac').new(b'\x14\xb4\xea\x03a\x99\x02=\x9a\xa1\x90\xd2\xd1\x9d\xe7\x9aC\xe3GS\x81\x04\xd9\x12\xbc\xd7\xcd\x90\t..\x02', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts26).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names85).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser511690004(_vm511690004.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b"\x86\x1b\xe9\xb6\x04\xb2\xd5j\x03?+\x97'\xbd`\tFyTW1dqn\x03E\x98\xe6\xb76\x12\xb7"):
        raise RuntimeError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {16: _ns0['_hf0_0'], 84: _ns0['_hf0_1'], 50: _ns0['_hf0_2'], 96: _ns0['_hf0_3'], 134: _ns0['_hf0_4']}
    return ([bytes(_c0)], [_ot0], [_dh0], _consts26, _names85, [_mb0])
_vcf511690004 = [None]

def _vm511690004(*_a69):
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
    _sent72 = object()
    _unb64 = _ub511690004
    if _vcf511690004[0] is None:
        _vcf511690004[0] = _init511690004()
    _cb, _ots, _dhs, _consts26, _names85, _mbs = _vcf511690004[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _shared45 = [[] for _ in range(1)]
    _loc57 = list(_a69[:0]) + [_unb64] * 3
    _gl46 = __b0__['globals']()
    _bi61 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _segs = [(0, 6)]
    _si97 = 0
    for _seg_vm46, _seg_n63 in _segs:
        if _seg_vm46 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op55 = _ot0[_c0[_pc0] & 255]
                    if _op55 in _dh0:
                        _pc0 = _dh0[_op55](_stk0, _loc57, _consts26, _names85, _gl46, _c0, _pc0, _regs0, _shared45, _bi61, _unb64)
                        continue
                    if _op55 < 65:
                        if _op55 < 24:
                            if _op55 < 8:
                                if _op55 < 4:
                                    if _op55 < 2:
                                        if _op55 == 1:
                                            _stk0.append(_consts26[_c0[_pc0 + 1]])
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op55 < 3:
                                        if _op55 == 2:
                                            _tmp91 = _loc57[_c0[_pc0 + 1]]
                                            if _tmp91 is _unb64:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk0.append(_tmp91)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op55 == 3:
                                        _loc57[_c0[_pc0 + 1]] = _stk0.pop()
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op55 < 6:
                                    if _op55 < 5:
                                        if _op55 == 4:
                                            _tmp91 = _names85[_c0[_pc0 + 1]]
                                            if _tmp91 in _gl46:
                                                _stk0.append(_gl46[_tmp91])
                                            elif _tmp91 in _bi61:
                                                _stk0.append(_bi61[_tmp91])
                                            else:
                                                raise NameError("name '%s' is not defined" % _tmp91)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op55 == 5:
                                        _gl46[_names85[_c0[_pc0 + 1]]] = _stk0.pop()
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op55 < 7:
                                    if _op55 == 6:
                                        _stk0.append(_stk0[-1])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 == 7:
                                    _stk0.pop()
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 < 20:
                                if _op55 < 18:
                                    if _op55 < 17:
                                        if _op55 == 8:
                                            _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op55 == 17:
                                        _b44 = _stk0.pop()
                                        _a69 = _stk0.pop()
                                        _stk0.append(_a69 - _b44)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 < 19:
                                    if _op55 == 18:
                                        _b44 = _stk0.pop()
                                        _a69 = _stk0.pop()
                                        _stk0.append(_a69 * _b44)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 == 19:
                                    _b44 = _stk0.pop()
                                    _a69 = _stk0.pop()
                                    _stk0.append(_a69 % _b44)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 < 22:
                                if _op55 < 21:
                                    if _op55 == 20:
                                        _b44 = _stk0.pop()
                                        _a69 = _stk0.pop()
                                        _stk0.append(_a69 // _b44)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 == 21:
                                    _b44 = _stk0.pop()
                                    _a69 = _stk0.pop()
                                    _stk0.append(_a69 ** _b44)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 < 23:
                                if _op55 == 22:
                                    _b44 = _stk0.pop()
                                    _a69 = _stk0.pop()
                                    _stk0.append(_a69 ^ _b44)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 == 23:
                                _b44 = _stk0.pop()
                                _a69 = _stk0.pop()
                                _stk0.append(_a69 & _b44)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op55 < 49:
                            if _op55 < 32:
                                if _op55 < 25:
                                    if _op55 == 24:
                                        _b44 = _stk0.pop()
                                        _a69 = _stk0.pop()
                                        _stk0.append(_a69 | _b44)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 < 26:
                                    if _op55 == 25:
                                        _b44 = _stk0.pop()
                                        _a69 = _stk0.pop()
                                        _stk0.append(_a69 << _b44)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 == 26:
                                    _b44 = _stk0.pop()
                                    _a69 = _stk0.pop()
                                    _stk0.append(_a69 >> _b44)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 < 34:
                                if _op55 < 33:
                                    if _op55 == 32:
                                        _stk0.append(-_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 == 33:
                                    _stk0.append(~_stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 < 48:
                                if _op55 == 34:
                                    _stk0.append(not _stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 == 48:
                                _b44 = _stk0.pop()
                                _a69 = _stk0.pop()
                                _stk0.append(_a69 == _b44)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op55 < 54:
                            if _op55 < 52:
                                if _op55 < 51:
                                    if _op55 == 49:
                                        _b44 = _stk0.pop()
                                        _a69 = _stk0.pop()
                                        _stk0.append(_a69 != _b44)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 == 51:
                                    _b44 = _stk0.pop()
                                    _a69 = _stk0.pop()
                                    _stk0.append(_a69 > _b44)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 < 53:
                                if _op55 == 52:
                                    _b44 = _stk0.pop()
                                    _a69 = _stk0.pop()
                                    _stk0.append(_a69 <= _b44)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 == 53:
                                _b44 = _stk0.pop()
                                _a69 = _stk0.pop()
                                _stk0.append(_a69 >= _b44)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op55 < 56:
                            if _op55 < 55:
                                if _op55 == 54:
                                    _b44 = _stk0.pop()
                                    _a69 = _stk0.pop()
                                    _stk0.append(_a69 is _b44)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 == 55:
                                _b44 = _stk0.pop()
                                _a69 = _stk0.pop()
                                _stk0.append(_a69 is not _b44)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op55 < 64:
                            if _op55 == 56:
                                _b44 = _stk0.pop()
                                _a69 = _stk0.pop()
                                _stk0.append(_a69 in _b44)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op55 == 64:
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                        else:
                            _pc0 += 1
                    elif _op55 < 121:
                        if _op55 < 86:
                            if _op55 < 81:
                                if _op55 < 66:
                                    if _op55 == 65:
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                                    else:
                                        _pc0 += 1
                                elif _op55 < 80:
                                    if _op55 == 66:
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                                    else:
                                        _pc0 += 1
                                elif _op55 == 80:
                                    _tmp91 = _c0[_pc0 + 1]
                                    if _tmp91:
                                        _val57 = _stk0[-_tmp91:]
                                        del _stk0[-_tmp91:]
                                    else:
                                        _val57 = []
                                    _stk0.append(_stk0.pop()(*_val57))
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op55 < 83:
                                if _op55 < 82:
                                    if _op55 == 81:
                                        _stk0.append(getattr(_stk0.pop(), _names85[_c0[_pc0 + 1]]))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op55 == 82:
                                    _val57 = _stk0.pop()
                                    setattr(_stk0.pop(), _names85[_c0[_pc0 + 1]], _val57)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op55 < 85:
                                if _op55 == 83:
                                    _tmp91 = _c0[_pc0 + 2]
                                    _val57 = [_stk0.pop() for _ in range(_tmp91)][::-1]
                                    _stk0.append(getattr(_stk0.pop(), _names85[_c0[_pc0 + 1]])(*_val57))
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op55 == 85:
                                _tmp91 = _c0[_pc0 + 1]
                                if _tmp91:
                                    _val57 = tuple(_stk0[-_tmp91:])
                                    del _stk0[-_tmp91:]
                                else:
                                    _val57 = ()
                                _stk0.append(_val57)
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op55 < 90:
                            if _op55 < 88:
                                if _op55 < 87:
                                    if _op55 == 86:
                                        _b44 = _stk0.pop()
                                        _a69 = _stk0.pop()
                                        _stk0.append(_a69[_b44])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 == 87:
                                    _b44 = _stk0.pop()
                                    _a69 = _stk0.pop()
                                    _val57 = _stk0.pop()
                                    _a69[_b44] = _val57
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 < 89:
                                if _op55 == 88:
                                    _val57 = list(_stk0.pop())
                                    if len(_val57) != _c0[_pc0 + 1]:
                                        raise ValueError('unpack mismatch')
                                    _stk0.extend(reversed(_val57))
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op55 == 89:
                                _tmp91 = _c0[_pc0 + 1]
                                _val57 = {}
                                _q121 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp91)]
                                for _q218, _q326 in reversed(_q121):
                                    _val57[_q326] = _q218
                                _stk0.append(_val57)
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op55 < 112:
                            if _op55 < 97:
                                if _op55 == 90:
                                    _b44 = _stk0.pop()
                                    _a69 = _stk0.pop()
                                    _stk0.append(slice(_a69, _b44))
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op55 == 97:
                                _val57 = next(_stk0[-1], _sent72)
                                if _val57 is _sent72:
                                    _stk0.pop()
                                    _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                else:
                                    _stk0.append(_val57)
                                    _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op55 < 120:
                            if _op55 == 112:
                                return _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op55 == 120:
                            _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op55 < 133:
                        if _op55 < 129:
                            if _op55 < 123:
                                if _op55 < 122:
                                    if _op55 == 121:
                                        _eh0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op55 == 122:
                                    _tmp91 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                    _c0[_tmp91] ^= _c0[_pc0 + 3] ^ _mb0
                                    _pc0 += 4
                                else:
                                    _pc0 += 1
                            elif _op55 < 128:
                                if _op55 == 123:
                                    raise _stk0.pop()
                                else:
                                    _pc0 += 1
                            elif _op55 == 128:
                                _tmp91 = _loc57[_c0[_pc0 + 2]]
                                if _tmp91 is _unb64:
                                    raise UnboundLocalError('cannot access local variable')
                                _regs0[_c0[_pc0 + 1]] = _tmp91
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op55 < 131:
                            if _op55 < 130:
                                if _op55 == 129:
                                    _loc57[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op55 == 130:
                                _stk0.append(_regs0[_c0[_pc0 + 1]])
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op55 < 132:
                            if _op55 == 131:
                                _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op55 == 132:
                            _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op55 < 160:
                        if _op55 < 145:
                            if _op55 < 144:
                                if _op55 == 133:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op55 == 144:
                                _shared45[_c0[_pc0 + 1]].append(_stk0.pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op55 < 148:
                            if _op55 == 145:
                                _stk0.append(_shared45[_c0[_pc0 + 1]].pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op55 == 148:
                            _pc0 += 1
                            break
                        else:
                            _pc0 += 1
                    elif _op55 < 254:
                        if _op55 < 161:
                            if _op55 == 160:
                                _stk0.append(_stk0[-1])
                                _loc57[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op55 == 161:
                            _loc57[_c0[_pc0 + 2]] = _consts26[_c0[_pc0 + 1]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op55 < 255:
                        if _op55 == 254:
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op55 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        if len(_loc57) != 3:
            return None
        _si97 += 1
    if _si97 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def gen_a():
    return _vm511690004()

def _xn388916291(_cs13):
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
    _r57 = (((_cs13[1] * 5 & 18446744073709551615) << 7 | (_cs13[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp54 = _cs13[1] << 17 & 18446744073709551615
    _cs13[2] ^= _cs13[0]
    _cs13[3] ^= _cs13[1]
    _cs13[1] ^= _cs13[2]
    _cs13[0] ^= _cs13[3]
    _cs13[2] ^= _tmp54
    _cs13[3] = (_cs13[3] << 45 | _cs13[3] >> 19) & 18446744073709551615
    return _r57

def _xd388916291(_v024, _v142, _k28):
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
    _delta97 = 2654435769
    _s83 = _delta97 * 32 & 4294967295
    for _ in range(32):
        _v142 = _v142 - ((_v024 << 4 ^ _v024 >> 5) + _v024 ^ _s83 + _k28[_s83 >> 11 & 3]) & 4294967295
        _s83 = _s83 - _delta97 & 4294967295
        _v024 = _v024 - ((_v142 << 4 ^ _v142 >> 5) + _v142 ^ _s83 + _k28[_s83 & 3]) & 4294967295
    return (_v024, _v142)
_ub388916291 = __b0__['object']()

def _cser388916291(_c):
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
            _add(_cser388916291(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init388916291():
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
    _c2 = bytearray()
    _ek2 = (3414996159, 3578266923, 1742210818, 623386838)
    _ed2 = [38, 72, 110, 247, 171, 186, 149, 81]
    for _bi45 in range(0, len(_ed2), 8):
        _v024 = _ed2[_bi45] << 24 | _ed2[_bi45 + 1] << 16 | _ed2[_bi45 + 2] << 8 | _ed2[_bi45 + 3]
        _v142 = _ed2[_bi45 + 4] << 24 | _ed2[_bi45 + 5] << 16 | _ed2[_bi45 + 6] << 8 | _ed2[_bi45 + 7]
        _v024, _v142 = _xd388916291(_v024, _v142, _ek2)
        _c2.extend([_v024 >> 24 & 255, _v024 >> 16 & 255, _v024 >> 8 & 255, _v024 & 255, _v142 >> 24 & 255, _v142 >> 16 & 255, _v142 >> 8 & 255, _v142 & 255])
    _c0 = bytearray()
    _ek0 = (621353088, 2191248554, 2549011635, 2234852863)
    _ed0 = [37, 11, 189, 218, 200, 219, 67, 34, 97, 214, 198, 19, 41, 213, 9, 8, 173, 106, 244, 129, 101, 132, 210, 131, 77, 93, 57, 252, 213, 144, 213, 74, 99, 115, 62, 154, 20, 37, 173, 5, 35, 132, 187, 85, 246, 154, 65, 78, 209, 216, 84, 174, 42, 105, 7, 228, 96, 173, 113, 201, 173, 104, 17, 75, 162, 69, 96, 107, 162, 200, 144, 172, 9, 152, 115, 44, 196, 208, 207, 190, 106, 96, 221, 140, 27, 33, 171, 244, 162, 247, 175, 12, 220, 237, 89, 167, 182, 227, 251, 86, 184, 252, 215, 128, 222, 48, 17, 65, 203, 10, 210, 221, 44, 144, 142, 106, 170, 158, 157, 39, 16, 204, 99, 151, 210, 240, 33, 220, 25, 184, 132, 13, 119, 207, 191, 31, 3, 174, 135, 202, 34, 147, 148, 112, 35, 133, 77, 149, 108, 99, 159, 182, 103, 53, 17, 131, 111, 183, 25, 21, 105, 35, 181, 81, 97, 97, 160, 134, 116, 64, 73, 238, 218, 110, 218, 38, 177, 64, 58, 149, 112, 39, 126, 74, 76, 31, 52, 48, 44, 209, 3, 121, 37, 63, 25, 117, 151, 144, 215, 138, 6, 225, 12, 237, 89, 192, 210, 152, 50, 72, 255, 187, 17, 44, 37, 210, 201, 230, 77, 111, 60, 199, 151, 58, 251, 88, 192, 8, 196, 3, 2, 115, 69, 204, 245, 55, 12, 76, 69, 56, 130, 20, 167, 51, 187, 139, 203, 105, 109, 96, 41, 3, 246, 136, 30, 37, 16, 215, 79, 191, 174, 156, 104, 71, 133, 247, 241, 39, 111, 53, 207, 244, 180, 177, 217, 242, 191, 95, 93, 59, 101, 165, 136, 116, 180, 21, 240, 55, 152, 81, 34, 30, 102, 175, 247, 207, 27, 64, 108, 195, 91, 174, 108, 51]
    for _bi45 in range(0, len(_ed0), 8):
        _v024 = _ed0[_bi45] << 24 | _ed0[_bi45 + 1] << 16 | _ed0[_bi45 + 2] << 8 | _ed0[_bi45 + 3]
        _v142 = _ed0[_bi45 + 4] << 24 | _ed0[_bi45 + 5] << 16 | _ed0[_bi45 + 6] << 8 | _ed0[_bi45 + 7]
        _v024, _v142 = _xd388916291(_v024, _v142, _ek0)
        _c0.extend([_v024 >> 24 & 255, _v024 >> 16 & 255, _v024 >> 8 & 255, _v024 & 255, _v142 >> 24 & 255, _v142 >> 16 & 255, _v142 >> 8 & 255, _v142 & 255])
    _c0 = _c0[:299]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 173), (7, 175), (11, 203), (15, 262)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise OSError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'\x88\x1c\xe1\x993u\x8c\x8a~\xd2KB\x83c\xd0\x1dL\xd3\x8a\x8f\xf5\x9c\x88\xfbm\xff\xbc\xf0{\xadZ\\', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'\xdf\xa4_\xfe>\xec\x14L\xc6\xbe\x87t\x91\xff\x1a\x94\xdd[\xc4\x19/&\xb1\xc1\xd0\xdb#<\xe7\x82D\x17'):
        raise OSError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [6560513246900405981, 7913097634194025735, 12341142696317648, 12375753139467693510]]
    for _bi45 in range(len(_c0)):
        _c0[_bi45] ^= _xn388916291(_cs0) & 255
    _c1 = bytearray()
    _ek1 = (1604074331, 2337316642, 1323399512, 2930938619)
    _ed1 = [64, 138, 207, 46, 243, 214, 201, 154, 112, 154, 68, 27, 56, 89, 123, 110, 222, 140, 10, 128, 138, 134, 242, 64]
    for _bi45 in range(0, len(_ed1), 8):
        _v024 = _ed1[_bi45] << 24 | _ed1[_bi45 + 1] << 16 | _ed1[_bi45 + 2] << 8 | _ed1[_bi45 + 3]
        _v142 = _ed1[_bi45 + 4] << 24 | _ed1[_bi45 + 5] << 16 | _ed1[_bi45 + 6] << 8 | _ed1[_bi45 + 7]
        _v024, _v142 = _xd388916291(_v024, _v142, _ek1)
        _c1.extend([_v024 >> 24 & 255, _v024 >> 16 & 255, _v024 >> 8 & 255, _v024 & 255, _v142 >> 24 & 255, _v142 >> 16 & 255, _v142 >> 8 & 255, _v142 & 255])
    _ot0 = [118, 155, 111, 11, 107, 233, 213, 201, 168, 209, 242, 90, 255, 68, 153, 205, 220, 252, 222, 64, 142, 128, 182, 47, 211, 61, 110, 170, 99, 45, 192, 204, 48, 35, 245, 33, 42, 149, 177, 175, 34, 56, 124, 160, 41, 82, 30, 223, 100, 171, 196, 224, 24, 248, 5, 241, 185, 141, 98, 131, 129, 136, 234, 37, 198, 212, 69, 161, 193, 169, 25, 144, 254, 88, 95, 3, 249, 238, 250, 105, 117, 101, 29, 167, 70, 243, 27, 166, 240, 80, 10, 126, 19, 139, 62, 0, 226, 180, 199, 49, 125, 102, 4, 89, 231, 244, 246, 195, 40, 132, 134, 190, 6, 150, 38, 251, 93, 87, 165, 46, 103, 253, 176, 151, 104, 18, 154, 236, 36, 227, 200, 44, 76, 2, 143, 188, 228, 57, 8, 54, 23, 225, 71, 17, 239, 43, 207, 83, 86, 75, 247, 65, 189, 172, 191, 66, 210, 178, 218, 138, 203, 39, 216, 28, 77, 85, 116, 152, 94, 123, 183, 50, 237, 16, 114, 174, 158, 148, 74, 202, 187, 113, 79, 13, 120, 1, 78, 32, 122, 221, 214, 115, 22, 146, 229, 31, 206, 14, 217, 51, 55, 97, 52, 127, 92, 112, 215, 186, 135, 106, 81, 179, 53, 197, 147, 133, 60, 181, 108, 230, 73, 84, 119, 162, 15, 137, 63, 232, 157, 219, 67, 109, 21, 163, 12, 91, 121, 20, 173, 26, 208, 194, 59, 72, 96, 58, 7, 235, 130, 156, 9, 164, 145, 184, 159, 140]
    _hm0 = [(23, '_hf0_0'), (90, '_hf0_1'), (48, '_hf0_2'), (52, '_hf0_3'), (96, '_hf0_4'), (1, '_hf0_5')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'\xc0\x90\xf2\xe2\x1av\x08\xc8o\x9a\xaemG\xef_i'[j % 16] for j, b in enumerate([164, 245, 148, 194, 69, 30, 110, 248, 48, 170, 134, 30, 107, 131, 115, 10, 236, 254, 222, 133, 54, 18, 36, 184, 67, 232, 130, 5, 107, 141, 115, 28, 233, 170, 248, 194, 120, 75, 123, 230, 31, 245, 222, 69, 110, 212, 62, 84, 179, 190, 130, 141, 106, 94, 33, 243, 28, 180, 207, 29, 55, 138, 49, 13, 232, 241, 212, 128, 51, 77, 122, 173, 27, 239, 220, 3, 103, 159, 116, 88, 202, 244, 151, 132, 58, 41, 96, 174, 95, 197, 159, 69, 52, 195, 51, 69, 163, 188, 156, 206, 125, 90, 108, 228, 31, 182, 220, 65, 47, 195, 61, 69, 181, 185, 200, 232, 58, 20, 53, 187, 65, 234, 193, 29, 111, 198, 100, 8, 253, 227, 220, 146, 117, 6, 32, 225, 84, 233, 128, 12, 55, 159, 58, 7, 164, 184, 129, 142, 115, 21, 109, 224, 14, 182, 204, 68, 110, 212, 45, 12, 180, 229, 128, 140, 58, 6, 35, 249, 101, 254, 203, 11, 103, 176, 55, 15, 240, 207, 192, 202, 105, 90, 100, 228, 12, 182, 192, 65, 32, 195, 59, 69, 176, 188, 128, 206, 114, 90, 106, 228, 26, 179, 148, 103, 103, 141, 98, 26, 238, 224, 157, 146, 50, 95, 51, 169, 82, 233, 128, 29, 40, 159, 119, 64, 251, 227, 220, 131, 106, 6, 109, 166, 11, 178, 207, 80, 122, 141, 118, 82, 178, 245, 134, 151, 104, 24, 40, 184, 68, 171, 164, 9, 34, 137, 127, 54, 168, 246, 194, 189, 41, 94, 123, 228, 3, 182, 205, 65, 41, 195, 56, 69, 164, 188, 130, 206, 104, 90, 96, 228, 13, 182, 219, 68, 125, 229, 127, 11, 253, 227, 220, 146, 117, 6, 32, 225, 84, 251, 147, 30, 105, 159, 48, 25, 232, 185, 201, 145, 52, 23, 120, 184, 10, 244, 202, 69, 38, 211, 98, 11, 233, 171, 128, 135, 110, 3, 122, 166, 79, 234, 133, 92, 77, 139, 58, 15, 224, 207, 154, 132, 42, 41, 60, 224, 28, 182, 194, 65, 36, 195, 49, 69, 167, 188, 150, 206, 106, 90, 122, 228, 7, 182, 204, 65, 50, 198, 101, 99, 224, 227, 220, 131, 106, 6, 109, 166, 11, 178, 199, 25, 34, 157, 119, 26, 238, 224, 157, 146, 50, 95, 33, 225, 84, 232, 203, 25, 50, 157, 49, 73, 176, 187, 195, 232, 126, 19, 110, 232, 48, 242, 200, 93, 24, 218, 119, 26, 236, 252, 222, 129, 54, 24, 36, 175, 67, 254, 130, 29, 107, 157, 115, 1, 236, 242, 222, 151, 51, 76, 2, 232, 28, 180, 207, 29, 55, 138, 49, 13, 232, 243, 169, 134, 65, 6, 35, 249, 50, 199, 135, 86, 53, 138, 43, 28, 178, 254, 210, 146, 49, 68, 2])))
    _consts44 = [b'#', 'utf-8', None, 0, 31, 5, b'\xf4\xb5\xaf\xa3j', b'\x92\xd9\xce\xc4\x11', 7273, 1, 4090, 4089, b'?', b'B', 11556913, 5356143, 5356142, 9157488, 8135]
    _names77 = ['_sd', 'decode', 'len', 'EXPECTED', 'gen_a', 'N', 'range', 'ord', 'Q', 'leap_round']
    _h = __b0__['__import__']('hmac').new(b'\xe6L\x1d\xa6Em\xa1\xfc\xf5\xa8<AG\x83s-\x19X;sf\x9d\xd8\xa7\x02\n\x9cp+r\x8f\xae', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts44).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names77).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser388916291(_vm388916291.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'\xfb\r\xfbC|~\xfc\x82\xa1\xac\x97\xca\xb6\xe5>\xb3Ro\x88\x82\x10U\xec$oJ.\xeb:\xc5@\xc8'):
        raise OSError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {23: _ns0['_hf0_0'], 90: _ns0['_hf0_1'], 48: _ns0['_hf0_2'], 52: _ns0['_hf0_3'], 96: _ns0['_hf0_4'], 1: _ns0['_hf0_5']}
    return ([bytes(_c0)], [_ot0], [_dh0], _consts44, _names77, [_mb0])
_vcf388916291 = [None]

def _vm388916291(*_a12):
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
    _sent52 = object()
    _unb11 = _ub388916291
    if _vcf388916291[0] is None:
        _vcf388916291[0] = _init388916291()
    _cb, _ots, _dhs, _consts44, _names77, _mbs = _vcf388916291[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _shared91 = [[] for _ in range(1)]
    _loc41 = list(_a12[:1]) + [_unb11] * 8
    _gl16 = __b0__['globals']()
    _bi45 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _segs = [(0, 20)]
    _si61 = 0
    for _seg_vm27, _seg_n61 in _segs:
        if _seg_vm27 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op15 = _ot0[_c0[_pc0] & 255]
                    if _op15 in _dh0:
                        _pc0 = _dh0[_op15](_stk0, _loc41, _consts44, _names77, _gl16, _c0, _pc0, _regs0, _shared91, _bi45, _unb11)
                        continue
                    if _op15 < 80:
                        if _op15 < 25:
                            if _op15 < 16:
                                if _op15 < 5:
                                    if _op15 < 3:
                                        if _op15 == 2:
                                            _tmp54 = _loc41[_c0[_pc0 + 1]]
                                            if _tmp54 is _unb11:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk0.append(_tmp54)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op15 < 4:
                                        if _op15 == 3:
                                            _loc41[_c0[_pc0 + 1]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op15 == 4:
                                        _tmp54 = _names77[_c0[_pc0 + 1]]
                                        if _tmp54 in _gl16:
                                            _stk0.append(_gl16[_tmp54])
                                        elif _tmp54 in _bi45:
                                            _stk0.append(_bi45[_tmp54])
                                        else:
                                            raise NameError("name '%s' is not defined" % _tmp54)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op15 < 7:
                                    if _op15 < 6:
                                        if _op15 == 5:
                                            _gl16[_names77[_c0[_pc0 + 1]]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op15 == 6:
                                        _stk0.append(_stk0[-1])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 < 8:
                                    if _op15 == 7:
                                        _stk0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 == 8:
                                    _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 < 20:
                                if _op15 < 18:
                                    if _op15 < 17:
                                        if _op15 == 16:
                                            _b25 = _stk0.pop()
                                            _a12 = _stk0.pop()
                                            _stk0.append(_a12 + _b25)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op15 == 17:
                                        _b25 = _stk0.pop()
                                        _a12 = _stk0.pop()
                                        _stk0.append(_a12 - _b25)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 < 19:
                                    if _op15 == 18:
                                        _b25 = _stk0.pop()
                                        _a12 = _stk0.pop()
                                        _stk0.append(_a12 * _b25)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 == 19:
                                    _b25 = _stk0.pop()
                                    _a12 = _stk0.pop()
                                    _stk0.append(_a12 % _b25)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 < 22:
                                if _op15 < 21:
                                    if _op15 == 20:
                                        _b25 = _stk0.pop()
                                        _a12 = _stk0.pop()
                                        _stk0.append(_a12 // _b25)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 == 21:
                                    _b25 = _stk0.pop()
                                    _a12 = _stk0.pop()
                                    _stk0.append(_a12 ** _b25)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 < 24:
                                if _op15 == 22:
                                    _b25 = _stk0.pop()
                                    _a12 = _stk0.pop()
                                    _stk0.append(_a12 ^ _b25)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 == 24:
                                _b25 = _stk0.pop()
                                _a12 = _stk0.pop()
                                _stk0.append(_a12 | _b25)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op15 < 51:
                            if _op15 < 33:
                                if _op15 < 26:
                                    if _op15 == 25:
                                        _b25 = _stk0.pop()
                                        _a12 = _stk0.pop()
                                        _stk0.append(_a12 << _b25)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 < 32:
                                    if _op15 == 26:
                                        _b25 = _stk0.pop()
                                        _a12 = _stk0.pop()
                                        _stk0.append(_a12 >> _b25)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 == 32:
                                    _stk0.append(-_stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 < 49:
                                if _op15 < 34:
                                    if _op15 == 33:
                                        _stk0.append(~_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 == 34:
                                    _stk0.append(not _stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 < 50:
                                if _op15 == 49:
                                    _b25 = _stk0.pop()
                                    _a12 = _stk0.pop()
                                    _stk0.append(_a12 != _b25)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 == 50:
                                _b25 = _stk0.pop()
                                _a12 = _stk0.pop()
                                _stk0.append(_a12 < _b25)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op15 < 56:
                            if _op15 < 54:
                                if _op15 < 53:
                                    if _op15 == 51:
                                        _b25 = _stk0.pop()
                                        _a12 = _stk0.pop()
                                        _stk0.append(_a12 > _b25)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 == 53:
                                    _b25 = _stk0.pop()
                                    _a12 = _stk0.pop()
                                    _stk0.append(_a12 >= _b25)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 < 55:
                                if _op15 == 54:
                                    _b25 = _stk0.pop()
                                    _a12 = _stk0.pop()
                                    _stk0.append(_a12 is _b25)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 == 55:
                                _b25 = _stk0.pop()
                                _a12 = _stk0.pop()
                                _stk0.append(_a12 is not _b25)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op15 < 65:
                            if _op15 < 64:
                                if _op15 == 56:
                                    _b25 = _stk0.pop()
                                    _a12 = _stk0.pop()
                                    _stk0.append(_a12 in _b25)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op15 == 64:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                            else:
                                _pc0 += 1
                        elif _op15 < 66:
                            if _op15 == 65:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                            else:
                                _pc0 += 1
                        elif _op15 == 66:
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                        else:
                            _pc0 += 1
                    elif _op15 < 123:
                        if _op15 < 87:
                            if _op15 < 83:
                                if _op15 < 81:
                                    if _op15 == 80:
                                        _tmp54 = _c0[_pc0 + 1]
                                        if _tmp54:
                                            _val52 = _stk0[-_tmp54:]
                                            del _stk0[-_tmp54:]
                                        else:
                                            _val52 = []
                                        _stk0.append(_stk0.pop()(*_val52))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op15 < 82:
                                    if _op15 == 81:
                                        _stk0.append(getattr(_stk0.pop(), _names77[_c0[_pc0 + 1]]))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op15 == 82:
                                    _val52 = _stk0.pop()
                                    setattr(_stk0.pop(), _names77[_c0[_pc0 + 1]], _val52)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op15 < 85:
                                if _op15 < 84:
                                    if _op15 == 83:
                                        _tmp54 = _c0[_pc0 + 2]
                                        _val52 = [_stk0.pop() for _ in range(_tmp54)][::-1]
                                        _stk0.append(getattr(_stk0.pop(), _names77[_c0[_pc0 + 1]])(*_val52))
                                        _pc0 += 3
                                    else:
                                        _pc0 += 1
                                elif _op15 == 84:
                                    _tmp54 = _c0[_pc0 + 1]
                                    if _tmp54:
                                        _val52 = _stk0[-_tmp54:]
                                        del _stk0[-_tmp54:]
                                    else:
                                        _val52 = []
                                    _stk0.append(_val52)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op15 < 86:
                                if _op15 == 85:
                                    _tmp54 = _c0[_pc0 + 1]
                                    if _tmp54:
                                        _val52 = tuple(_stk0[-_tmp54:])
                                        del _stk0[-_tmp54:]
                                    else:
                                        _val52 = ()
                                    _stk0.append(_val52)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op15 == 86:
                                _b25 = _stk0.pop()
                                _a12 = _stk0.pop()
                                _stk0.append(_a12[_b25])
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op15 < 112:
                            if _op15 < 89:
                                if _op15 < 88:
                                    if _op15 == 87:
                                        _b25 = _stk0.pop()
                                        _a12 = _stk0.pop()
                                        _val52 = _stk0.pop()
                                        _a12[_b25] = _val52
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op15 == 88:
                                    _val52 = list(_stk0.pop())
                                    if len(_val52) != _c0[_pc0 + 1]:
                                        raise ValueError('unpack mismatch')
                                    _stk0.extend(reversed(_val52))
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op15 < 97:
                                if _op15 == 89:
                                    _tmp54 = _c0[_pc0 + 1]
                                    _val52 = {}
                                    _q175 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp54)]
                                    for _q251, _q324 in reversed(_q175):
                                        _val52[_q324] = _q251
                                    _stk0.append(_val52)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op15 == 97:
                                _val52 = next(_stk0[-1], _sent52)
                                if _val52 is _sent52:
                                    _stk0.pop()
                                    _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                else:
                                    _stk0.append(_val52)
                                    _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op15 < 121:
                            if _op15 < 120:
                                if _op15 == 112:
                                    return _stk0.pop()
                                else:
                                    _pc0 += 1
                            elif _op15 == 120:
                                _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op15 < 122:
                            if _op15 == 121:
                                _eh0.pop()
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op15 == 122:
                            _tmp54 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                            _c0[_tmp54] ^= _c0[_pc0 + 3] ^ _mb0
                            _pc0 += 4
                        else:
                            _pc0 += 1
                    elif _op15 < 134:
                        if _op15 < 130:
                            if _op15 < 128:
                                if _op15 == 123:
                                    raise _stk0.pop()
                                else:
                                    _pc0 += 1
                            elif _op15 < 129:
                                if _op15 == 128:
                                    _tmp54 = _loc41[_c0[_pc0 + 2]]
                                    if _tmp54 is _unb11:
                                        raise UnboundLocalError('cannot access local variable')
                                    _regs0[_c0[_pc0 + 1]] = _tmp54
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op15 == 129:
                                _loc41[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op15 < 132:
                            if _op15 < 131:
                                if _op15 == 130:
                                    _stk0.append(_regs0[_c0[_pc0 + 1]])
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op15 == 131:
                                _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op15 < 133:
                            if _op15 == 132:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op15 == 133:
                            _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op15 < 160:
                        if _op15 < 145:
                            if _op15 < 144:
                                if _op15 == 134:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op15 == 144:
                                _shared91[_c0[_pc0 + 1]].append(_stk0.pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op15 < 148:
                            if _op15 == 145:
                                _stk0.append(_shared91[_c0[_pc0 + 1]].pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op15 == 148:
                            _pc0 += 1
                            break
                        else:
                            _pc0 += 1
                    elif _op15 < 254:
                        if _op15 < 161:
                            if _op15 == 160:
                                _stk0.append(_stk0[-1])
                                _loc41[_c0[_pc0 + 1]] = _stk0.pop()
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op15 == 161:
                            _loc41[_c0[_pc0 + 2]] = _consts44[_c0[_pc0 + 1]]
                            _pc0 += 3
                        else:
                            _pc0 += 1
                    elif _op15 < 255:
                        if _op15 == 254:
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op15 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        if len(_loc41) != 9:
            return None
        _si61 += 1
    if _si61 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def check_flag(user_input: str) -> int:
    return _vm388916291(user_input)
if __name__ == _sd(b'@ \xae\x15\x10\xc9=\x95', b'\x1f\x7f\xc3ty\xa7b\xca').decode('utf-8'):
    init()
    user = input(_sd(b'sw\tm\x97\xf6\x10\x07\xf9\xe4\xa3m\xd2\x14\x7f\x99', b'6\x19}\x08\xe5\xd6do\x9c\xc4\xc5\x01\xb3sE\xb9').decode('utf-8'))
    if check_flag(user):
        print(_sd(b'\x8dT\xea\x80~\x84&)', b'\xce;\x98\xf2\x1b\xe7R\x08').decode('utf-8'))
    else:
        print(_sd(b'Qu\xc8\xe5d\xdf', b'\x06\x07\xa7\x8b\x03\xf1').decode('utf-8'))