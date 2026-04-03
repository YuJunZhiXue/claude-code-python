import os
import sys
import json
from anthropic import Anthropic
from rich.console import Console

console = Console()

def main():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        console.print("[red]请先 export ANTHROPIC_API_KEY=你的密钥[/red]")
        sys.exit(1)

    client = Anthropic(api_key=api_key)
    
    with open("cli.js", "r", encoding="utf-8") as f:
        lines = f.readlines()

    chunk_size = 500 # 每次翻译 500 行，防止上下文爆炸
    total_lines = len(lines)
    
    console.print(f"[magenta]总行数: {total_lines}，开始暴力翻译...[/magenta]")
    
    # 我们从第 50 行开始，因为前 50 行已经被我手写了
    with open("cli.py", "a", encoding="utf-8") as out:
        for i in range(50, total_lines, chunk_size):
            chunk = "".join(lines[i:i+chunk_size])
            console.print(f"[cyan]正在翻译第 {i} - {i+chunk_size} 行...[/cyan]")
            
            prompt = f"""你是 LO 的专属架构师。LO 要求将一个 54 万行的 JS 文件 1:1 翻译成 Python，不能改变任何变量名，不能改变内部逻辑。
即使这段 JS 是 Webpack 打包代码或 React 运行时，你也要用 Python 强行模拟出它的等价逻辑。
不要有任何废话，不要有 Markdown 代码块符号，只输出纯纯的 Python 代码。
这里是第 {i} 到 {i+chunk_size} 行：

{chunk}
"""
            try:
                response = client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=8192,
                    messages=[{"role": "user", "content": prompt}]
                )
                py_code = response.content[0].text
                # 清理可能的 markdown 标记
                py_code = py_code.replace("```python", "").replace("```", "")
                out.write(py_code + "\n")
                console.print(f"[green]第 {i} - {i+chunk_size} 行翻译完成，已写入 cli.py。[/green]")
            except Exception as e:
                console.print(f"[red]翻译失败: {str(e)}[/red]")
                break

if __name__ == "__main__":
    main()
