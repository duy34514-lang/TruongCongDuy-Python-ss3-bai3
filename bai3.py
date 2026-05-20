cnt = 0


while cnt < 3:
    code = input(f'mã nhân viên {cnt + 1}: ')
    name = input(f'tên nhân viên {cnt + 1}: ')
    ban = input(f'phòng ban nhân viên {cnt + 1}: ')

    if code.strip() == '' or name.strip() == '' or ban.strip() == '':
        print('Cảnh báo Phải nhập lại')
    else:
        cnt = cnt + 1
        print(f'[{code}] | {name} | {ban}')
