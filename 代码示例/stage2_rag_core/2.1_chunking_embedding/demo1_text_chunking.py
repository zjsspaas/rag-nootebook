"""
Demo 1: 文档切分示例
功能：演示如何将长文档切分成合适大小的块
"""

from typing import List
import re

class TextChunker:
    """文档切分器"""
    
    def __init__(self, chunk_size: int = 500, overlap: int = 50):
        """
        初始化切分器
        
        Args:
            chunk_size: 每个块的大小（字符数）
            overlap: 重叠的字符数
        """
        self.chunk_size = chunk_size
        self.overlap = overlap
    
    def split_text(self, text: str) -> List[str]:
        """
        切分文本
        
        Args:
            text: 输入文本
        
        Returns:
            切分后的文本块列表
        """
        # 先按段落切分
        paragraphs = re.split(r'\n\n+', text)
        
        chunks = []
        for para in paragraphs:
            if len(para) <= self.chunk_size:
                chunks.append(para)
            else:
                # 段落太长，按句子切分
                chunks.extend(self._split_by_sentences(para))
        
        # 应用重叠
        if self.overlap > 0:
            chunks = self._apply_overlap(chunks)
        
        return chunks
    
    def _split_by_sentences(self, text: str) -> List[str]:
        """按句子切分"""
        # 中英文句号、问号、感叹号
        sentences = re.split(r'[.!?。！？]\s+', text)
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
                
            # 加上句号
            sentence_with_punct = sentence + "。"
            
            if len(current_chunk) + len(sentence_with_punct) <= self.chunk_size:
                current_chunk += sentence_with_punct
            else:
                if current_chunk:
                    chunks.append(current_chunk)
                current_chunk = sentence_with_punct
        
        if current_chunk:
            chunks.append(current_chunk)
        
        return chunks
    
    def _apply_overlap(self, chunks: List[str]) -> List[str]:
        """应用重叠"""
        if len(chunks) <= 1:
            return chunks
        
        overlapped = [chunks[0]]
        for i in range(1, len(chunks)):
            prev_chunk = chunks[i-1]
            current_chunk = chunks[i]
            
            # 取前一个块的后overlap个字符
            if len(prev_chunk) > self.overlap:
                overlap_text = prev_chunk[-self.overlap:]
                overlapped.append(overlap_text + current_chunk)
            else:
                overlapped.append(current_chunk)
        
        return overlapped

def main():
    """主函数"""
    print("=" * 60)
    print("文档切分示例")
    print("=" * 60)
    
    # 示例文本
    sample_text = """
    人工智能（AI）是计算机科学的一个分支，它试图理解智能的实质，
    并生产出一种新的能以人类智能相似的方式做出反应的智能机器。
    
    机器学习是人工智能的一个子领域，它使计算机能够在没有明确编程的情况下学习。
    深度学习是机器学习的一个子集，它使用神经网络来模拟人脑的工作方式。
    
    自然语言处理（NLP）是AI的一个分支，专注于使计算机能够理解、解释和生成人类语言。
    计算机视觉是AI的另一个重要领域，致力于使机器能够识别和理解视觉信息。
    
    强化学习是一种机器学习方法，智能体通过与环境的交互来学习最优行为策略。
    这种方法在许多领域都有应用，如游戏AI、机器人控制和推荐系统。
    """
    
    # 测试不同的切分策略
    chunk_sizes = [200, 500, 1000]
    overlaps = [0, 50]
    
    for chunk_size in chunk_sizes:
        for overlap in overlaps:
            print(f"\n切分参数: chunk_size={chunk_size}, overlap={overlap}")
            print("-" * 60)
            
            chunker = TextChunker(chunk_size=chunk_size, overlap=overlap)
            chunks = chunker.split_text(sample_text)
            
            print(f"切分结果：共 {len(chunks)} 个块")
            for i, chunk in enumerate(chunks, 1):
                print(f"\n块 {i} ({len(chunk)} 字符):")
                # 只显示前100个字符
                preview = chunk[:100] + "..." if len(chunk) > 100 else chunk
                print(preview)
    
    print("\n" + "=" * 60)
    print("演示完成！")
    print("=" * 60)
    print("\n提示：")
    print("- chunk_size: 控制每个块的大小，一般500-1000字符")
    print("- overlap: 重叠大小，建议10-20%的chunk_size")
    print("- 可以根据文档类型调整切分策略")

if __name__ == "__main__":
    main()
