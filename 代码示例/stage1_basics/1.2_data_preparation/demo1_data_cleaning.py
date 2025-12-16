"""
Demo 1: 数据清洗示例
功能：演示如何清洗文档数据，去除重复、清理格式等
"""

import os
import re
import pandas as pd
from pathlib import Path
from typing import List, Dict

class DataCleaner:
    """数据清洗器"""
    
    def __init__(self):
        self.cleaned_data = []
    
    def clean_text(self, text: str) -> str:
        """
        清理文本格式
        
        Args:
            text: 原始文本
        
        Returns:
            清洗后的文本
        """
        if not text:
            return ""
        
        # 去除多余空白
        text = re.sub(r'\s+', ' ', text)
        
        # 去除特殊控制字符
        text = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', text)
        
        # 去除常见的页眉页脚模式
        text = re.sub(r'第\d+页.*?共\d+页', '', text)
        text = re.sub(r'版权所有.*?公司', '', text)
        
        # 去除多余的空行
        text = re.sub(r'\n\s*\n', '\n', text)
        
        return text.strip()
    
    def remove_duplicates(self, texts: List[str]) -> List[str]:
        """
        去除重复文本
        
        Args:
            texts: 文本列表
        
        Returns:
            去重后的文本列表
        """
        seen = set()
        unique_texts = []
        
        for text in texts:
            # 使用前100字符的hash判断相似度
            text_hash = hash(text[:100] if len(text) > 100 else text)
            if text_hash not in seen:
                seen.add(text_hash)
                unique_texts.append(text)
        
        return unique_texts
    
    def process_document(self, file_path: str) -> str:
        """
        处理单个文档
        
        Args:
            file_path: 文件路径
        
        Returns:
            处理后的文本
        """
        ext = Path(file_path).suffix.lower()
        
        try:
            if ext == '.txt':
                return self._process_txt(file_path)
            elif ext == '.md':
                return self._process_txt(file_path)
            else:
                print(f"不支持的文件格式: {ext}，跳过文件: {file_path}")
                return ""
        except Exception as e:
            print(f"处理文件 {file_path} 时出错: {e}")
            return ""
    
    def _process_txt(self, file_path: str) -> str:
        """处理文本文件"""
        encodings = ['utf-8', 'gbk', 'gb2312', 'latin-1']
        
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue
        
        print(f"无法解码文件: {file_path}")
        return ""
    
    def clean_dataset(self, input_dir: str, output_file: str):
        """
        清洗整个数据集
        
        Args:
            input_dir: 输入目录
            output_file: 输出文件路径
        """
        input_path = Path(input_dir)
        all_texts = []
        
        # 遍历所有文件
        if not input_path.exists():
            print(f"输入目录不存在: {input_dir}")
            return None
        
        for file_path in input_path.rglob('*'):
            if file_path.is_file() and file_path.suffix.lower() in ['.txt', '.md']:
                print(f"处理文件: {file_path.name}")
                text = self.process_document(str(file_path))
                if text:
                    cleaned_text = self.clean_text(text)
                    if len(cleaned_text) > 50:  # 过滤太短的文本
                        all_texts.append({
                            'source': str(file_path.relative_to(input_path)),
                            'text': cleaned_text,
                            'length': len(cleaned_text)
                        })
        
        if not all_texts:
            print("没有找到有效的文档")
            return None
        
        # 去除重复
        texts_only = [item['text'] for item in all_texts]
        unique_texts = self.remove_duplicates(texts_only)
        
        # 保存结果
        df = pd.DataFrame([
            item for item in all_texts 
            if item['text'] in unique_texts
        ])
        
        # 创建输出目录
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        df.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"\n清洗完成！")
        print(f"- 共处理 {len(all_texts)} 条数据")
        print(f"- 去重后 {len(df)} 条数据")
        print(f"- 保存到: {output_file}")
        
        return df

def main():
    """主函数"""
    print("=" * 60)
    print("数据清洗示例")
    print("=" * 60)
    
    # 创建示例数据目录
    sample_data_dir = Path("sample_data")
    sample_data_dir.mkdir(exist_ok=True)
    
    # 创建示例文件
    sample_files = {
        "doc1.txt": "这是一个测试文档。\n\n它包含一些内容。\n\n还有一些额外的信息。",
        "doc2.txt": "这是另一个文档。\n\n它也有一些内容。\n\n和第一个文档类似。",
        "doc3.txt": "这个文档包含重复的内容。\n\n这是另一个文档。\n\n它也有一些内容。"
    }
    
    print("\n创建示例数据...")
    for filename, content in sample_files.items():
        file_path = sample_data_dir / filename
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  创建: {file_path}")
    
    # 执行清洗
    print("\n开始数据清洗...")
    cleaner = DataCleaner()
    
    output_file = "cleaned_data.csv"
    df = cleaner.clean_dataset(str(sample_data_dir), output_file)
    
    if df is not None:
        # 显示统计信息
        print("\n数据统计:")
        print(f"- 总文档数: {len(df)}")
        print(f"- 平均文本长度: {df['length'].mean():.0f} 字符")
        print(f"- 最短文本: {df['length'].min()} 字符")
        print(f"- 最长文本: {df['length'].max()} 字符")
        
        # 显示前几条数据
        print("\n前3条数据预览:")
        for i, row in df.head(3).iterrows():
            print(f"\n文档 {i+1} ({row['source']}):")
            print(f"  长度: {row['length']} 字符")
            print(f"  内容: {row['text'][:100]}...")
    
    print("\n" + "=" * 60)
    print("演示完成！")
    print("=" * 60)
    print("\n提示：")
    print("- 可以根据实际需求调整清洗规则")
    print("- 支持更多文件格式（PDF、Word等）需要安装相应库")
    print("- 大规模数据清洗建议使用批处理")

if __name__ == "__main__":
    main()
