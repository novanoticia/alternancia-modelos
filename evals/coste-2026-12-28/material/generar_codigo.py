"""Genera los siete módulos con 16 errores a partir de la biblioteca estándar de Python 3.13.18.

Uso: python generar_codigo.py DESTINO_NUEVO
Los originales son de la Python Software Foundation y no se copian en este repositorio.
"""
import hashlib,sys
import pathlib,textwrap,json,collections
D=pathlib.Path(textwrap.__file__).parent;W=pathlib.Path(sys.argv[1]);W.mkdir(parents=True)
M=[('difflib','self.autojunk and n >= 200','self.autojunk and n > 200'),
('difflib','if j >= bhi:','if j > bhi:'),
('difflib','s.quick_ratio() >= cutoff','s.quick_ratio() > cutoff'),
('difflib','min(j2, j1+n)\n\n        nn','min(j2, i1+n)\n\n        nn'),
('difflib','i1, j1 = max(i1, i2-n), max(j1, j2-n)','i1, j1 = max(i1, i2-n), max(j1, i2-n)'),
('difflib','if i1 + k1 == i2 and j1 + k1 == j2:','if i1 + k1 == i2 or j1 + k1 == j2:'),
('textwrap',"chunks[-1].strip() == '' and lines:","chunks[-1].strip() == '':"),
('textwrap','if chunks and len(chunks[-1]) > width:','if chunks and len(chunks[-1]) >= width:'),
('textwrap','cur_len + len(self.placeholder) <= width):','cur_len + len(self.placeholder) < width):'),
('shlex','self.filestack.appendleft(','self.filestack.append('),
('heapq','if elem < top:','if elem <= top:'),
('sched','            self._queue.remove(event)\n            heapq.heapify(self._queue)\n','            self._queue.remove(event)\n'),
('fractions','if q2 > max_denominator:','if q2 >= max_denominator:'),
('csv','        row = next(self.reader)\n        self.line_num = self.reader.line_num','        row = next(self.reader)\n        self.line_num += 1'),
('csv','while row == []:','if row == []:'),
('csv','if lf < lr:','if lf <= lr:')]
fs={};pos=[]
for f,a,b in M:
    t=fs.get(f)
    if t is None:
        t=(D/(f+'.py')).read_text()
        if f=='difflib': t=t[:t.index('\nclass Differ')]
    assert t.count(a)==1,(f,a,t.count(a)); fs[f]=t.replace(a,b)
SUMAS={
 "csv.py": "278841c3cfc73cff6f11801b156d44d1ceba6c7b9b9a83d76c99d28f3b36776d",
 "difflib.py": "a0369ff8d6db83a53df8d55db9760f704dd538960625716982ab981f49fb5b76",
 "fractions.py": "60beb7af2f2256b96f59ded7992a1299f7ca0005d245ad5f90a26641c161fb9c",
 "heapq.py": "e2c18813d3f4626d81930952da07c94347b2ac59488fdedde707e686dc1a1c4a",
 "sched.py": "31b5d769625545156b21ffb64faa6bcc66e25ab57e4c430ce016e821847a24d6",
 "shlex.py": "4ae684c545cceb6856eaf33919c371b9bb3d19313bec4d3824319862ef29845e",
 "textwrap.py": "6b54c4bb9ba358580a0c7ecb896684f51b67f23694a9ae167ba5046e2a10c34e"
}
for f,t in fs.items():
    (W/(f+'.py')).write_text(t)
    if hashlib.sha256(t.encode()).hexdigest()!=SUMAS[f+'.py']: sys.exit(f'{f}.py no coincide con el usado: revisa la versión de Python')
print('OK: siete archivos idénticos a los usados')
