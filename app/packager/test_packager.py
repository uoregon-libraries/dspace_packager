import packager

def test_sup_dirname():
  names = ['Smith_oregon_0171A_13909_DATA.xml', 'Smith_oregon_0171A_13909.pdf', 'Smith_oregon_0171A_263/', 'Smith_oregon_0171A_263/Smith_sup_2.csv', 'Smith_oregon_0171A_263/Smith_sup_1.txt', 'Smith_oregon_0171A_263/IMG_3194.mov']
  dirname, newdirname = packager.sup_dirname(names)
  assert dirname == 'Smith_oregon_0171A_263/'
  assert newdirname == 'Smith_oregon_0171A_13909'
