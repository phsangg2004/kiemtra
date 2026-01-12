import unittest
import math
import datetime
from ptb2 import ptb2


class HTMLResult(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.rows = [] 

    def addSuccess(self, test):
        self.rows.append((test._testMethodName, "ĐẠT", ""))

    def addFailure(self, test, err):
        
        msg = str(err[1]).split('\n')[0].replace("AssertionError: ", "")
        self.rows.append((test._testMethodName, "KHÔNG ĐẠT", msg))

    def addError(self, test, err):
        self.rows.append((test._testMethodName, "LỖI", str(err[1])))


class TestGiaiPTB2(unittest.TestCase):
    
    def test_2_nghiem_phan_biet(self):
        result = ptb2(1, 4, 2)
        self.assertIsInstance(result, tuple)
        sorted_result = sorted(result)
        self.assertTrue(math.isclose(sorted_result[0], 1.0))
        self.assertTrue(math.isclose(sorted_result[1], 2.0))

    def test_nghiem_kep(self):
        result = ptb2(1, 2, 1)
        self.assertEqual(result, -1.0)

    def test_vo_nghiem(self):
        result = ptb2(1, 0, 1)
        self.assertEqual(result, 'false')


if __name__ == '__main__':
    suite = unittest.TestLoader().loadTestsFromTestCase(TestGiaiPTB2)
    result_capturer = HTMLResult()
    suite.run(result_capturer)

    
    total = len(result_capturer.rows)
    passed = sum(1 for r in result_capturer.rows if r[1] == "ĐẠT")
    fails = sum(1 for r in result_capturer.rows if r[1] == "KHÔNG ĐẠT")
    errors = sum(1 for r in result_capturer.rows if r[1] == "LỖI")
    
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

   
    table_rows_html = ""
    for name, status, detail in result_capturer.rows:
        color = "green" if status == "ĐẠT" else "red"
        table_rows_html += f"""
        <tr>
            <td>{name}</td>
            <td style="color: {color}; font-weight: bold;">{status}</td>
            <td>{detail}</td>
        </tr>"""

   
    html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <title>Kết quả kiểm thử PTB2</title>
  <style>
    body {{ font-family: Arial, sans-serif; padding: 20px; background-color: #f4f4f9; }}
    .box {{ background: #fff; padding: 15px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); margin-bottom: 20px; }}
    table {{ width: 100%; border-collapse: collapse; background: #fff; }}
    th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
    th {{ background-color: #007bff; color: white; }}
    tr:nth-child(even) {{ background-color: #f9f9f9; }}
  </style>
</head>
<body>
  <h2>KẾT QUẢ KIỂM THỬ: GIẢI PHƯƠNG TRÌNH BẬC 2</h2>
  
  <div class="box">
    <p><b>Thời gian:</b> {now}</p>
    <p>
        <b>Tổng số test:</b> {total} &nbsp;|&nbsp; 
        <b style="color:green">ĐẠT: {passed}</b> &nbsp;|&nbsp; 
        <b style="color:red">KHÔNG ĐẠT: {fails}</b> &nbsp;|&nbsp; 
        <b style="color:orange">LỖI: {errors}</b>
    </p>
  </div>

  <div class="box">
    <table>
        <thead>
        <tr>
            <th>Tên hàm test</th>
            <th width="150px">Trạng thái</th>
            <th>Chi tiết lỗi</th>
        </tr>
        </thead>
        <tbody>
        {table_rows_html}
        </tbody>
    </table>
  </div>
</body>
</html>
"""

    with open('ketqua.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("Đã chạy xong. Kiểm tra file 'ketqua.html'.")