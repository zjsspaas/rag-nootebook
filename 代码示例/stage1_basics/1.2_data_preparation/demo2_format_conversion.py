"""
Demo 2: 格式转换示例
功能：演示如何将不同格式的文档转换为文本格式
"""

from pathlib import Path
from typing import List
import os

class FormatConverter:
    """格式转换器"""
    
    def __init__(self):
        self.supported_formats = {
            '.txt': self._convert_txt,
            '.md': self._convert_md,
            '.pdf': self._convert_pdf,
            '.docx': self._convert_docx,
            '.xlsx': self._convert_excel,
        }
    
    def convert_file(self, file_path: str, output_path: str = None) -> str:
        """
        转换单个文件
        
        Args:
            file_path: 输入文件路径
            output_path: 输出文件路径（可选）
        
        Returns:
            转换后的文本内容
        """
        file_path_obj = Path(file_path)
        ext = file_path_obj.suffix.lower()
        
        if ext not in self.supported_formats:
            raise ValueError(f"不支持的文件格式: {ext}")
        
        # 转换文件
        converter = self.supported_formats[ext]
        text = converter(str(file_path))
        
        # 保存到输出文件
        if output_path:
            output_path_obj = Path(output_path)
            output_path_obj.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path_obj, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"已保存到: {output_path}")
        
        return text
    
    def _convert_txt(self, file_path: str) -> str:
        """转换文本文件"""
        encodings = ['utf-8', 'gbk', 'gb2312', 'latin-1']
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue
        raise ValueError(f"无法解码文件: {file_path}")
    
    def _convert_md(self, file_path: str) -> str:
        """转换Markdown文件（与txt相同）"""
        return self._convert_txt(file_path)
    
    def _convert_pdf(self, file_path: str) -> str:
        """转换PDF文件"""
        try:
            import pdfplumber
            text = ""
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n\n"
            return text
        except ImportError:
            raise ImportError("需要安装pdfplumber: pip install pdfplumber")
        except Exception as e:
            raise ValueError(f"PDF转换失败: {e}")
    
    def _convert_docx(self, file_path: str) -> str:
        """转换Word文件"""
        try:
            from docx import Document
            doc = Document(file_path)
            text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
            return text
        except ImportError:
            raise ImportError("需要安装python-docx: pip install python-docx")
        except Exception as e:
            raise ValueError(f"Word转换失败: {e}")
    
    def _convert_excel(self, file_path: str) -> str:
        """转换Excel文件"""
        try:
            import pandas as pd
            # 读取所有sheet
            excel_file = pd.ExcelFile(file_path)
            text_parts = []
            
            for sheet_name in excel_file.sheet_names:
                df = pd.read_excel(excel_file, sheet_name=sheet_name)
                text_parts.append(f"Sheet: {sheet_name}\n")
                text_parts.append(df.to_string(index=False))
                text_parts.append("\n\n")
            
            return "\n".join(text_parts)
        except ImportError:
            raise ImportError("需要安装pandas和openpyxl: pip install pandas openpyxl")
        except Exception as e:
            raise ValueError(f"Excel转换失败: {e}")
    
    def convert_directory(self, input_dir: str, output_dir: str):
        """
        批量转换目录中的所有文件
        
        Args:
            input_dir: 输入目录
            output_dir: 输出目录
        """
        input_path = Path(input_dir)
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        converted_count = 0
        failed_count = 0
        
        for file_path in input_path.rglob('*'):
            if file_path.is_file():
                ext = file_path.suffix.lower()
                if ext in self.supported_formats:
                    try:
                        # 保持相对路径结构
                        relative_path = file_path.relative_to(input_path)
                        output_file = output_path / relative_path.with_suffix('.txt')
                        
                        print(f"转换: {file_path.name} -> {output_file.name}")
                        self.convert_file(str(file_path), str(output_file))
                        converted_count += 1
                    except Exception as e:
                        print(f"转换失败 {file_path.name}: {e}")
                        failed_count += 1
        
        print(f"\n转换完成:")
        print(f"- 成功: {converted_count} 个文件")
        print(f"- 失败: {failed_count} 个文件")

def main():
    """主函数"""
    print("=" * 60)
    print("格式转换示例")
    print("=" * 60)
    
    converter = FormatConverter()
    
    # 创建示例数据
    sample_dir = Path("sample_data")
    sample_dir.mkdir(exist_ok=True)
    
    # 创建示例文本文件
    sample_text = """这是一个示例文档。

它包含多行文本。

用于演示格式转换功能。"""
    
    sample_file = sample_dir / "sample.txt"
    with open(sample_file, 'w', encoding='utf-8') as f:
        f.write(sample_text)
    
    print(f"\n创建示例文件: {sample_file}")
    
    # 转换单个文件
    print("\n转换单个文件...")
    try:
        text = converter.convert_file(str(sample_file))
        print(f"转换成功，内容长度: {len(text)} 字符")
        print(f"内容预览: {text[:100]}...")
    except Exception as e:
        print(f"转换失败: {e}")
    
    # 批量转换示例
    print("\n批量转换示例（如果有多个文件）...")
    output_dir = Path("converted_output")
    try:
        converter.convert_directory(str(sample_dir), str(output_dir))
    except Exception as e:
        print(f"批量转换出错: {e}")
    
    print("\n" + "=" * 60)
    print("演示完成！")
    print("=" * 60)
    print("\n提示：")
    print("- 支持PDF需要: pip install pdfplumber")
    print("- 支持Word需要: pip install python-docx")
    print("- 支持Excel需要: pip install pandas openpyxl")
    print("- 扫描版PDF需要OCR，可以使用pytesseract")

if __name__ == "__main__":
    main()
