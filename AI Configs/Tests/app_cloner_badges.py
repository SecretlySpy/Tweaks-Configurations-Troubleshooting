import unittest,sys,tempfile,struct,zlib,base64,xml.etree.ElementTree as ET
from pathlib import Path
base=Path(__file__).resolve().parents[1]
root=base/'AI Skills/Durable Skills/Packaged Skill Files/app-cloner'
sys.path.insert(0,str(root/'scripts'))
from badges import badge_spec, render_svg, write_svg
def chunk(name,data):
 return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data)&0xffffffff)
PNG=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',1,1,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(b'\x00\x30\x60\x90\xff'))+chunk(b'IEND',b'')
class BadgeChecks(unittest.TestCase):
 def test_palette(self):
  self.assertEqual([badge_spec(n,64)['color'] for n in range(2,10)],['#2563EB','#059669','#7C3AED','#D97706','#E11D48','#0891B2','#C026D3','#4F46E5'])
  self.assertEqual(badge_spec(10,64)['color'],badge_spec(2,64)['color'])
  self.assertEqual(badge_spec(10,64)['label'],'10')
 def test_invalid(self):
  for n,s in [(1,64),(True,64),(2.0,64),(2,15),(2,1025),(1000,64),(2,True)]:
   with self.assertRaises(ValueError): badge_spec(n,s)
 def test_size_and_bounds(self):
  self.assertGreater(badge_spec(2,16)['diameter']/16,badge_spec(2,256)['diameter']/256)
  for n in [2,9,10,999]:
   for s in [16,24,32,48,64,128,256,512,1024]:
    g=badge_spec(n,s); self.assertGreaterEqual(g['center']-g['diameter']/2,0);self.assertLessEqual(g['center']+g['diameter']/2,s);self.assertGreater(g['font_size'],0)
 def test_svg(self):
  ns={'s':'http://www.w3.org/2000/svg'}
  xml=ET.fromstring(render_svg(PNG,3,64))
  self.assertEqual(xml.attrib['viewBox'],'0 0 64 64')
  self.assertEqual(xml.find('s:text',ns).text,'3')
  self.assertEqual(xml.find('s:circle',ns).attrib['fill'],'#059669')
  self.assertEqual(xml.find('s:circle',ns).attrib['stroke'],'#FFFFFF')
  self.assertIn(base64.b64encode(PNG).decode(),render_svg(PNG,3,64))
  self.assertEqual(render_svg(PNG,3,64),render_svg(PNG,3,64))
 def test_exclusive_output(self):
  with tempfile.TemporaryDirectory() as d:
   src=Path(d)/'original.png';src.write_bytes(PNG);out=Path(d)/'badge.svg'
   write_svg(src,out,2,32);before=out.read_bytes()
   with self.assertRaises(FileExistsError):write_svg(src,out,3,32)
   self.assertEqual(out.read_bytes(),before);self.assertEqual(src.read_bytes(),PNG)
 def test_reject_non_png_or_wrong_destination(self):
  with self.assertRaises(ValueError):render_svg(b'<svg>bad</svg>',2,64)
  with tempfile.TemporaryDirectory() as d:
   src=Path(d)/'original.png';src.write_bytes(PNG)
   with self.assertRaises(ValueError):write_svg(src,src,2,32)
   self.assertEqual(src.read_bytes(),PNG)
if __name__=='__main__':unittest.main()
