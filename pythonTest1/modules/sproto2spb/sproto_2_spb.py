import pysproto

# 读取sproto文件内容
with open('c2s.sproto', 'r') as f:
    sproto_content = f.read()

byte_text = sproto_content.encode()
# 编译sproto内容
sp = pysproto.Sproto(byte_text)

# 生成spb文件内容
spb_content = sp.dump()

# 将spb内容写入文件
with open('your_file.spb', 'wb') as f:
    f.write(spb_content)