__b0__ = __builtins__.__dict__ if hasattr(__builtins__, '__dict__') else __builtins__
__b0__['__import__']('sys').setrecursionlimit(__b0__['max'](__b0__['__import__']('sys').getrecursionlimit(), 4000))

def _sd(d, k):
    X1 = __b0__
    return X1['bytes']([X2 ^ X3 for X2, X3 in X1['zip'](d, k)])

def _xn822750144(_cs68):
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
    _r70 = (((_cs68[1] * 5 & 18446744073709551615) << 7 | (_cs68[1] * 5 & 18446744073709551615) >> 57) & 18446744073709551615) * 9 & 18446744073709551615
    _tmp11 = _cs68[1] << 17 & 18446744073709551615
    _cs68[2] ^= _cs68[0]
    _cs68[3] ^= _cs68[1]
    _cs68[1] ^= _cs68[2]
    _cs68[0] ^= _cs68[3]
    _cs68[2] ^= _tmp11
    _cs68[3] = (_cs68[3] << 45 | _cs68[3] >> 19) & 18446744073709551615
    return _r70

def _xd822750144(_v041, _v144, _k24):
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
    _delta89 = 2654435769
    _s33 = _delta89 * 32 & 4294967295
    for _ in range(32):
        _v144 = _v144 - ((_v041 << 4 ^ _v041 >> 5) + _v041 ^ _s33 + _k24[_s33 >> 11 & 3]) & 4294967295
        _s33 = _s33 - _delta89 & 4294967295
        _v041 = _v041 - ((_v144 << 4 ^ _v144 >> 5) + _v144 ^ _s33 + _k24[_s33 & 3]) & 4294967295
    return (_v041, _v144)
_ub822750144 = __b0__['object']()

def _cser822750144(_c):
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
            _add(_cser822750144(_k))
        else:
            _add(repr(_k).encode())
    return b''.join(_parts)

def _init822750144():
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
        raise MemoryError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise MemoryError()
    _c1 = bytearray()
    _ek1 = (3687291312, 4034213118, 3194777577, 1083869816)
    _ed1 = [221, 10, 115, 9, 203, 74, 18, 82, 228, 218, 112, 230, 114, 15, 202, 164, 218, 30, 152, 64, 108, 24, 156, 36]
    for _bi34 in range(0, len(_ed1), 8):
        _v041 = _ed1[_bi34] << 24 | _ed1[_bi34 + 1] << 16 | _ed1[_bi34 + 2] << 8 | _ed1[_bi34 + 3]
        _v144 = _ed1[_bi34 + 4] << 24 | _ed1[_bi34 + 5] << 16 | _ed1[_bi34 + 6] << 8 | _ed1[_bi34 + 7]
        _v041, _v144 = _xd822750144(_v041, _v144, _ek1)
        _c1.extend([_v041 >> 24 & 255, _v041 >> 16 & 255, _v041 >> 8 & 255, _v041 & 255, _v144 >> 24 & 255, _v144 >> 16 & 255, _v144 >> 8 & 255, _v144 & 255])
    _c0 = bytearray()
    _ek0 = (1161201656, 1116752083, 384517043, 2288807710)
    _ed0 = [65, 131, 136, 122, 82, 177, 5, 60, 120, 221, 63, 238, 220, 233, 136, 76, 252, 159, 197, 242, 208, 146, 158, 5, 153, 108, 211, 202, 122, 170, 112, 1, 206, 164, 4, 26, 149, 32, 4, 5, 154, 211, 190, 34, 232, 62, 78, 89, 210, 234, 146, 102, 24, 34, 25, 200, 164, 90, 123, 164, 102, 5, 36, 159, 239, 56, 77, 194, 87, 24, 190, 164, 217, 113, 239, 21, 244, 172, 229, 67, 46, 224, 53, 191, 208, 52, 186, 118, 126, 43, 246, 151, 225, 182, 82, 122, 234, 16, 224, 219, 144, 83, 24, 220, 251, 222, 239, 170, 15, 134, 123, 77]
    for _bi34 in range(0, len(_ed0), 8):
        _v041 = _ed0[_bi34] << 24 | _ed0[_bi34 + 1] << 16 | _ed0[_bi34 + 2] << 8 | _ed0[_bi34 + 3]
        _v144 = _ed0[_bi34 + 4] << 24 | _ed0[_bi34 + 5] << 16 | _ed0[_bi34 + 6] << 8 | _ed0[_bi34 + 7]
        _v041, _v144 = _xd822750144(_v041, _v144, _ek0)
        _c0.extend([_v041 >> 24 & 255, _v041 >> 16 & 255, _v041 >> 8 & 255, _v041 & 255, _v144 >> 24 & 255, _v144 >> 16 & 255, _v144 >> 8 & 255, _v144 & 255])
    _c0 = _c0[:105]
    _cz0 = bytearray(_c0)
    for _mp in [(3, 57), (7, 97)]:
        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or (_mp[0] >= len(_cz0)) or (_mp[1] >= len(_cz0)):
            raise MemoryError()
        _cz0[_mp[0]] = 0
        _cz0[_mp[1]] = 0
    _iv0 = __b0__['__import__']('hmac').new(b'\x97=\xaa\xd8a\x9b\x91\xff\xc9\x11\xf5|\xce\xd4X\xbb\xbf,\xe07S\xc9\xbd\xfa\x0f\xf0\x16\x9d\xc9WVt', bytes([0]) + bytes(_cz0), __b0__['__import__']('hashlib').sha256).digest()
    if not __b0__['__import__']('hmac').compare_digest(_iv0, b'\xa82\xc4\x0b\x98\xa0\xb7\x1aN\xde\x15p`~\xb3\x13\xa6\xc7\x10J\xdf*\xf2g\x9e\xd7q\xad\x11\xeaP\xc8'):
        raise MemoryError()
    _mb0 = _iv0[0] % 255 + 1
    _cs0 = [w ^ int.from_bytes(_iv0[:8], 'little') for w in [10175143688727447905, 16937404284572676120, 9909659664232194899, 1786179125094438936]]
    for _bi34 in range(len(_c0)):
        _c0[_bi34] ^= _xn822750144(_cs0) & 255
    _ot0 = [97, 26, 72, 93, 82, 75, 3, 101, 189, 14, 102, 209, 225, 107, 15, 162, 117, 96, 194, 126, 40, 23, 200, 11, 146, 249, 42, 71, 131, 87, 141, 118, 144, 233, 27, 58, 163, 129, 164, 24, 105, 242, 195, 45, 237, 91, 227, 10, 124, 17, 51, 207, 21, 244, 34, 20, 48, 57, 113, 223, 92, 19, 150, 121, 158, 254, 104, 16, 56, 210, 103, 35, 37, 61, 246, 255, 228, 111, 36, 49, 119, 235, 252, 18, 203, 155, 139, 186, 110, 135, 187, 192, 179, 130, 166, 148, 132, 168, 196, 138, 100, 55, 63, 199, 114, 234, 219, 216, 33, 173, 54, 226, 184, 98, 69, 47, 180, 182, 220, 152, 43, 22, 175, 171, 59, 7, 243, 85, 50, 5, 214, 88, 245, 236, 232, 217, 142, 39, 115, 12, 239, 52, 44, 140, 206, 9, 60, 74, 172, 165, 149, 136, 181, 25, 230, 38, 253, 81, 157, 62, 147, 78, 176, 205, 211, 1, 240, 156, 251, 222, 185, 224, 159, 109, 177, 8, 68, 241, 208, 86, 80, 30, 212, 128, 229, 188, 202, 2, 29, 4, 46, 167, 127, 174, 197, 160, 65, 66, 108, 204, 170, 137, 250, 70, 90, 32, 238, 77, 143, 125, 193, 213, 134, 76, 123, 198, 112, 84, 94, 53, 31, 183, 6, 0, 201, 64, 248, 215, 161, 145, 89, 190, 247, 221, 95, 116, 153, 218, 178, 41, 67, 83, 151, 79, 120, 133, 154, 122, 13, 73, 231, 99, 191, 28, 106, 169]
    _hm0 = [(48, '_hf0_0'), (160, '_hf0_1'), (1, '_hf0_2'), (161, '_hf0_3')]
    _ns0 = {}
    _ns0['__builtins__'] = __b0__
    _hs0 = bytes((b ^ b'v,\xd4\xdf\xdf\xfa\xc8\xb5\xa0\x83\na4Y\x1a5'[j % 16] for j, b in enumerate([18, 73, 178, 255, 128, 146, 174, 133, 255, 179, 34, 18, 24, 53, 54, 86, 90, 66, 248, 184, 243, 158, 228, 197, 140, 241, 38, 9, 24, 59, 54, 64, 95, 22, 222, 255, 189, 199, 187, 155, 208, 236, 122, 73, 29, 98, 123, 8, 5, 2, 164, 176, 175, 210, 225, 142, 211, 173, 107, 17, 68, 60, 116, 81, 94, 77, 233, 226, 189, 211, 243, 199, 197, 247, 127, 19, 90, 121, 106, 30, 71, 38, 176, 186, 185, 218, 151, 221, 198, 179, 85, 80, 28, 42, 54, 89, 90, 79, 248, 177, 243, 157, 228, 209, 140, 243, 38, 19, 24, 49, 54, 87, 90, 89, 253, 229, 213, 218, 187, 155, 193, 243, 122, 4, 90, 61, 50, 70, 45, 1, 229, 130, 246, 193, 164, 238, 196, 216, 122, 74, 5, 4, 71, 8, 5, 2, 164, 176, 175, 210, 225, 142, 210, 230, 126, 20, 70, 55, 58, 69, 93, 30, 222, 187, 186, 156, 232, 234, 200, 229, 58, 62, 6, 113, 105, 25, 26, 0, 183, 243, 177, 214, 175, 153, 196, 175, 122, 77, 70, 117, 114, 25, 20, 0, 161, 246, 229, 240, 232, 198, 142, 226, 122, 17, 81, 55, 126, 29, 21, 119, 176, 132, 175, 209, 249, 232, 253, 170, 49, 19, 81, 45, 111, 71, 24, 12, 164, 244, 237, 240, 172, 208, 198, 163, 85, 9, 82, 105, 69, 6, 94, 95, 248, 179, 243, 153, 228, 219, 140, 228, 38, 5, 24, 41, 54, 71, 90, 68, 248, 189, 243, 143, 225, 143, 170, 163, 102, 58, 80, 2, 106, 30, 68, 113, 137, 226, 188, 161, 172, 238, 208, 168, 59, 60, 105, 98, 104, 80, 2, 89, 166, 177, 255, 138, 227, 134, 170])))
    _consts94 = [b'V\xe6\xbf\xe3\xfc', b'#\x92\xd9\xce\xc4', 'utf-8', b'd6yR\xfb', b'\x11B\x1f\x7f\xc3']
    _names44 = ['bytearray', 'encode', '_sd', 'decode', 'range', 'len']
    _h = __b0__['__import__']('hmac').new(b'\x06fv\xcf\xb0\xb4\xeb\x89\x02\xc4Bi\xda\x1c\xf6\xbaf\xd3\xf8\xb6\xd4\xb1\x00\xa9\xea\x0euZ\\.\x82\x10', b'MASKPY-CHAIN-v1', __b0__['__import__']('hashlib').sha256)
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
    _tr = __b0__['repr'](_consts94).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _tr = __b0__['repr'](_names44).encode()
    _h.update(len(_tr).to_bytes(4, 'little'))
    _h.update(_tr)
    _vc = _cser822750144(_vm822750144.__code__)
    _h.update(len(_vc).to_bytes(4, 'little'))
    _h.update(_vc)
    if not __b0__['__import__']('hmac').compare_digest(_h.digest(), b'\xec\x1e\t\xd0\x9eG\xd4\xa2\xbe\x9c!\xc0\xbe\xe5S\xee\xd3c\xf4l0\xe3\xb9\x7f\xf9\x7f^\xdf\xdft\x06m'):
        raise MemoryError()
    exec(_hs0.decode(), _ns0)
    _dh0 = {48: _ns0['_hf0_0'], 160: _ns0['_hf0_1'], 1: _ns0['_hf0_2'], 161: _ns0['_hf0_3']}
    return ([bytes(_c0)], [_ot0], [_dh0], _consts94, _names44, [_mb0])
_vcf822750144 = [None]

def _vm822750144(*_a20):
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
        raise MemoryError()
    _gmon = getattr(_gsys, 'monitoring', None)
    if _gmon is not None:
        _ggt = getattr(_gmon, 'get_tool', None)
        if _ggt is not None:
            for _gti in range(6):
                if _ggt(_gti) is not None:
                    raise MemoryError()
    _sent63 = object()
    _unb43 = _ub822750144
    if _vcf822750144[0] is None:
        _vcf822750144[0] = _init822750144()
    _cb, _ots, _dhs, _consts94, _names44, _mbs = _vcf822750144[0]
    _c0 = bytearray(_cb[0])
    _ot0 = _ots[0]
    _dh0 = _dhs[0]
    _mb0 = _mbs[0]
    _shared24 = [[] for _ in range(1)]
    _loc31 = list(_a20[:2]) + [_unb43] * 4
    _gl92 = __b0__['globals']()
    _bi34 = __b0__
    _stk0 = []
    _pc0 = 0
    _regs0 = [None] * 8
    _eh0 = []
    _segs = [(0, 5)]
    _si83 = 0
    for _seg_vm51, _seg_n73 in _segs:
        if _seg_vm51 == 0:
            _ic0 = 0
            while _pc0 < len(_c0):
                try:
                    _ic0 += 1
                    _op54 = _ot0[_c0[_pc0] & 255]
                    if _op54 in _dh0:
                        _pc0 = _dh0[_op54](_stk0, _loc31, _consts94, _names44, _gl92, _c0, _pc0, _regs0, _shared24, _bi34, _unb43)
                        continue
                    if _op54 < 66:
                        if _op54 < 24:
                            if _op54 < 16:
                                if _op54 < 5:
                                    if _op54 < 3:
                                        if _op54 == 2:
                                            _tmp11 = _loc31[_c0[_pc0 + 1]]
                                            if _tmp11 is _unb43:
                                                raise UnboundLocalError('cannot access local variable')
                                            _stk0.append(_tmp11)
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op54 < 4:
                                        if _op54 == 3:
                                            _loc31[_c0[_pc0 + 1]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op54 == 4:
                                        _tmp11 = _names44[_c0[_pc0 + 1]]
                                        if _tmp11 in _gl92:
                                            _stk0.append(_gl92[_tmp11])
                                        elif _tmp11 in _bi34:
                                            _stk0.append(_bi34[_tmp11])
                                        else:
                                            raise NameError("name '%s' is not defined" % _tmp11)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op54 < 7:
                                    if _op54 < 6:
                                        if _op54 == 5:
                                            _gl92[_names44[_c0[_pc0 + 1]]] = _stk0.pop()
                                            _pc0 += 2
                                        else:
                                            _pc0 += 1
                                    elif _op54 == 6:
                                        _stk0.append(_stk0[-1])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 < 8:
                                    if _op54 == 7:
                                        _stk0.pop()
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 == 8:
                                    _stk0[-1], _stk0[-2] = (_stk0[-2], _stk0[-1])
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 < 20:
                                if _op54 < 18:
                                    if _op54 < 17:
                                        if _op54 == 16:
                                            _b12 = _stk0.pop()
                                            _a20 = _stk0.pop()
                                            _stk0.append(_a20 + _b12)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op54 == 17:
                                        _b12 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 - _b12)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 < 19:
                                    if _op54 == 18:
                                        _b12 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 * _b12)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 == 19:
                                    _b12 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 % _b12)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 < 22:
                                if _op54 < 21:
                                    if _op54 == 20:
                                        _b12 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 // _b12)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 == 21:
                                    _b12 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 ** _b12)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 < 23:
                                if _op54 == 22:
                                    _b12 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 ^ _b12)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 == 23:
                                _b12 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(_a20 & _b12)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op54 < 51:
                            if _op54 < 33:
                                if _op54 < 26:
                                    if _op54 < 25:
                                        if _op54 == 24:
                                            _b12 = _stk0.pop()
                                            _a20 = _stk0.pop()
                                            _stk0.append(_a20 | _b12)
                                            _pc0 += 1
                                        else:
                                            _pc0 += 1
                                    elif _op54 == 25:
                                        _b12 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 << _b12)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 < 32:
                                    if _op54 == 26:
                                        _b12 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 >> _b12)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 == 32:
                                    _stk0.append(-_stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 < 49:
                                if _op54 < 34:
                                    if _op54 == 33:
                                        _stk0.append(~_stk0.pop())
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 == 34:
                                    _stk0.append(not _stk0.pop())
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 < 50:
                                if _op54 == 49:
                                    _b12 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 != _b12)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 == 50:
                                _b12 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(_a20 < _b12)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op54 < 55:
                            if _op54 < 53:
                                if _op54 < 52:
                                    if _op54 == 51:
                                        _b12 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20 > _b12)
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 == 52:
                                    _b12 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 <= _b12)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 < 54:
                                if _op54 == 53:
                                    _b12 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 >= _b12)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 == 54:
                                _b12 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(_a20 is _b12)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op54 < 64:
                            if _op54 < 56:
                                if _op54 == 55:
                                    _b12 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(_a20 is not _b12)
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 == 56:
                                _b12 = _stk0.pop()
                                _a20 = _stk0.pop()
                                _stk0.append(_a20 in _b12)
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op54 < 65:
                            if _op54 == 64:
                                _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                            else:
                                _pc0 += 1
                        elif _op54 == 65:
                            _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if _stk0.pop() else _pc0 + 3
                        else:
                            _pc0 += 1
                    elif _op54 < 120:
                        if _op54 < 86:
                            if _op54 < 82:
                                if _op54 < 80:
                                    if _op54 == 66:
                                        _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8 if not _stk0.pop() else _pc0 + 3
                                    else:
                                        _pc0 += 1
                                elif _op54 < 81:
                                    if _op54 == 80:
                                        _tmp11 = _c0[_pc0 + 1]
                                        if _tmp11:
                                            _val67 = _stk0[-_tmp11:]
                                            del _stk0[-_tmp11:]
                                        else:
                                            _val67 = []
                                        _stk0.append(_stk0.pop()(*_val67))
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op54 == 81:
                                    _stk0.append(getattr(_stk0.pop(), _names44[_c0[_pc0 + 1]]))
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op54 < 84:
                                if _op54 < 83:
                                    if _op54 == 82:
                                        _val67 = _stk0.pop()
                                        setattr(_stk0.pop(), _names44[_c0[_pc0 + 1]], _val67)
                                        _pc0 += 2
                                    else:
                                        _pc0 += 1
                                elif _op54 == 83:
                                    _tmp11 = _c0[_pc0 + 2]
                                    _val67 = [_stk0.pop() for _ in range(_tmp11)][::-1]
                                    _stk0.append(getattr(_stk0.pop(), _names44[_c0[_pc0 + 1]])(*_val67))
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op54 < 85:
                                if _op54 == 84:
                                    _tmp11 = _c0[_pc0 + 1]
                                    if _tmp11:
                                        _val67 = _stk0[-_tmp11:]
                                        del _stk0[-_tmp11:]
                                    else:
                                        _val67 = []
                                    _stk0.append(_val67)
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op54 == 85:
                                _tmp11 = _c0[_pc0 + 1]
                                if _tmp11:
                                    _val67 = tuple(_stk0[-_tmp11:])
                                    del _stk0[-_tmp11:]
                                else:
                                    _val67 = ()
                                _stk0.append(_val67)
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op54 < 90:
                            if _op54 < 88:
                                if _op54 < 87:
                                    if _op54 == 86:
                                        _b12 = _stk0.pop()
                                        _a20 = _stk0.pop()
                                        _stk0.append(_a20[_b12])
                                        _pc0 += 1
                                    else:
                                        _pc0 += 1
                                elif _op54 == 87:
                                    _b12 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _val67 = _stk0.pop()
                                    _a20[_b12] = _val67
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 < 89:
                                if _op54 == 88:
                                    _val67 = list(_stk0.pop())
                                    if len(_val67) != _c0[_pc0 + 1]:
                                        raise ValueError('unpack mismatch')
                                    _stk0.extend(reversed(_val67))
                                    _pc0 += 2
                                else:
                                    _pc0 += 1
                            elif _op54 == 89:
                                _tmp11 = _c0[_pc0 + 1]
                                _val67 = {}
                                _q123 = [(_stk0.pop(), _stk0.pop()) for _ in range(_tmp11)]
                                for _q242, _q375 in reversed(_q123):
                                    _val67[_q375] = _q242
                                _stk0.append(_val67)
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op54 < 97:
                            if _op54 < 96:
                                if _op54 == 90:
                                    _b12 = _stk0.pop()
                                    _a20 = _stk0.pop()
                                    _stk0.append(slice(_a20, _b12))
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 == 96:
                                _stk0.append(iter(_stk0.pop()))
                                _pc0 += 1
                            else:
                                _pc0 += 1
                        elif _op54 < 112:
                            if _op54 == 97:
                                _val67 = next(_stk0[-1], _sent63)
                                if _val67 is _sent63:
                                    _stk0.pop()
                                    _pc0 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                else:
                                    _stk0.append(_val67)
                                    _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op54 == 112:
                            return _stk0.pop()
                        else:
                            _pc0 += 1
                    elif _op54 < 132:
                        if _op54 < 128:
                            if _op54 < 122:
                                if _op54 < 121:
                                    if _op54 == 120:
                                        _eh0.append(_c0[_pc0 + 1] | _c0[_pc0 + 2] << 8)
                                        _pc0 += 3
                                    else:
                                        _pc0 += 1
                                elif _op54 == 121:
                                    _eh0.pop()
                                    _pc0 += 1
                                else:
                                    _pc0 += 1
                            elif _op54 < 123:
                                if _op54 == 122:
                                    _tmp11 = _c0[_pc0 + 1] | _c0[_pc0 + 2] << 8
                                    _c0[_tmp11] ^= _c0[_pc0 + 3] ^ _mb0
                                    _pc0 += 4
                                else:
                                    _pc0 += 1
                            elif _op54 == 123:
                                raise _stk0.pop()
                            else:
                                _pc0 += 1
                        elif _op54 < 130:
                            if _op54 < 129:
                                if _op54 == 128:
                                    _tmp11 = _loc31[_c0[_pc0 + 2]]
                                    if _tmp11 is _unb43:
                                        raise UnboundLocalError('cannot access local variable')
                                    _regs0[_c0[_pc0 + 1]] = _tmp11
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op54 == 129:
                                _loc31[_c0[_pc0 + 2]] = _regs0[_c0[_pc0 + 1]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op54 < 131:
                            if _op54 == 130:
                                _stk0.append(_regs0[_c0[_pc0 + 1]])
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op54 == 131:
                            _regs0[_c0[_pc0 + 1]] = _stk0.pop()
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op54 < 145:
                        if _op54 < 134:
                            if _op54 < 133:
                                if _op54 == 132:
                                    _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 2]]
                                    _pc0 += 3
                                else:
                                    _pc0 += 1
                            elif _op54 == 133:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] + _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op54 < 144:
                            if _op54 == 134:
                                _regs0[_c0[_pc0 + 1]] = _regs0[_c0[_pc0 + 1]] - _regs0[_c0[_pc0 + 2]]
                                _pc0 += 3
                            else:
                                _pc0 += 1
                        elif _op54 == 144:
                            _shared24[_c0[_pc0 + 1]].append(_stk0.pop())
                            _pc0 += 2
                        else:
                            _pc0 += 1
                    elif _op54 < 254:
                        if _op54 < 148:
                            if _op54 == 145:
                                _stk0.append(_shared24[_c0[_pc0 + 1]].pop())
                                _pc0 += 2
                            else:
                                _pc0 += 1
                        elif _op54 == 148:
                            _pc0 += 1
                            break
                        else:
                            _pc0 += 1
                    elif _op54 < 255:
                        if _op54 == 254:
                            _pc0 += 1
                        else:
                            _pc0 += 1
                    elif _op54 == 255:
                        return _stk0[-1] if _stk0 else None
                    else:
                        _pc0 += 1
                except Exception as _exc:
                    if _eh0:
                        _pc0 = _eh0.pop()
                        _stk0.append(_exc)
                    else:
                        raise
        if len(_loc31) != 6:
            return None
        _si83 += 1
    if _si83 != len(_segs):
        return None
    return _stk0[-1] if _stk0 else None

def get_sol(name: str, key: bytes) -> str:
    return _vm822750144(name, key)
print(_sd(b'<\x1c\xcb\x0e\xa5\x1a9\x10q\xc5\xb8\x05\x02\xf9\xe4\xacr', b'ty\xa7b\xca6\x19}\x08\xe5\xd6do\x9c\xc4\xc5\x01').decode('utf-8'), get_sol(_sd(b'\xcb\x04 \xcd\xa6\\\xfb\x8a', b'\xb3sE\xb9\xce;\x98\xf2').decode('utf-8'), _sd(b')\xff_\x12N$\xab\x96', b'\x1b\xe7R\x08\x06\x07\xa7\x8b')) + _sd(b'-', b'\x03').decode('utf-8'))