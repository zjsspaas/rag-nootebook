"""
Demo 1: Hugging Face模型API调用示例
功能：演示如何使用Hugging Face Transformers库调用LLM模型
"""

from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

def load_model(model_name="distilgpt2"):
    """
    加载Hugging Face模型
    
    Args:
        model_name: 模型名称，可以使用：
            - "distilgpt2" (小型，快速，适合演示)
            - "gpt2" (标准GPT-2)
            - "uer/gpt2-chinese-cluecorpussmall" (中文模型)
    
    Returns:
        tokenizer: 分词器
        model: 模型
    """
    print(f"正在加载模型: {model_name}")
    print("首次运行需要下载模型，可能需要一些时间...")
    
    try:
        # 加载分词器
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        
        # 加载模型
        model = AutoModelForCausalLM.from_pretrained(model_name)
        
        # 设置pad_token（某些模型需要）
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token
        
        print("模型加载完成！")
        return tokenizer, model
    
    except Exception as e:
        print(f"加载模型失败: {e}")
        print("提示：确保网络连接正常，或使用镜像源")
        raise

def generate_text(tokenizer, model, prompt, max_length=50, temperature=0.7, device="cpu"):
    """
    生成文本
    
    Args:
        tokenizer: 分词器
        model: 模型
        prompt: 输入提示词
        max_length: 最大生成长度
        temperature: 温度参数（控制随机性，0-1之间）
        device: 设备（"cpu"或"cuda"）
    
    Returns:
        generated_text: 生成的文本
    """
    # 将模型移到指定设备
    model.to(device)
    model.eval()
    
    # 编码输入
    inputs = tokenizer(prompt, return_tensors="pt").to(device)
    
    # 生成文本
    with torch.no_grad():
        outputs = model.generate(
            inputs["input_ids"],
            max_length=max_length,
            num_return_sequences=1,
            temperature=temperature,
            do_sample=True if temperature > 0 else False,
            pad_token_id=tokenizer.pad_token_id
        )
    
    # 解码输出
    generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    return generated_text

def main():
    """主函数"""
    print("=" * 60)
    print("Hugging Face模型API调用示例")
    print("=" * 60)
    
    # 1. 加载模型
    print("\n步骤1: 加载模型")
    print("-" * 60)
    
    # 使用小模型进行演示（如果网络或资源有限）
    model_name = "distilgpt2"  # 可以改为其他模型
    
    try:
        tokenizer, model = load_model(model_name)
    except Exception as e:
        print(f"模型加载失败: {e}")
        return
    
    # 2. 准备输入
    print("\n步骤2: 准备输入")
    print("-" * 60)
    
    # 示例提示词
    prompts = [
        "The future of AI is",
        "Once upon a time",
        "In a world where"
    ]
    
    # 3. 生成文本
    print("\n步骤3: 生成文本")
    print("-" * 60)
    
    # 检测是否有GPU
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"使用设备: {device}")
    
    for i, prompt in enumerate(prompts, 1):
        print(f"\n示例 {i}:")
        print(f"提示词: {prompt}")
        
        try:
            # 生成文本
            generated_text = generate_text(
                tokenizer, 
                model, 
                prompt, 
                max_length=50, 
                temperature=0.7,
                device=device
            )
            
            print(f"生成结果: {generated_text}")
            
        except Exception as e:
            print(f"生成失败: {e}")
    
    # 4. 参数调优示例
    print("\n" + "=" * 60)
    print("参数调优示例")
    print("=" * 60)
    
    test_prompt = "The weather today is"
    
    print(f"\n测试提示词: {test_prompt}\n")
    
    temperatures = [0.1, 0.7, 1.0]
    for temp in temperatures:
        try:
            generated = generate_text(
                tokenizer, 
                model, 
                test_prompt, 
                max_length=30, 
                temperature=temp,
                device=device
            )
            print(f"Temperature {temp:.1f}: {generated}")
        except Exception as e:
            print(f"Temperature {temp:.1f}: 生成失败 - {e}")
    
    print("\n" + "=" * 60)
    print("演示完成！")
    print("=" * 60)
    print("\n提示：")
    print("- 可以尝试不同的模型（如中文模型）")
    print("- 调整temperature参数观察生成文本的变化")
    print("- 如果有GPU，可以设置device='cuda'提升速度")

if __name__ == "__main__":
    main()
