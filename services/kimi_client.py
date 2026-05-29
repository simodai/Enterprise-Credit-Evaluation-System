import json
import re
import time
from pathlib import Path
from openai import OpenAI
from flask import current_app


class KimiClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or current_app.config.get('KIMI_API_KEY')
        self.base_url = current_app.config.get('KIMI_BASE_URL', "https://api.moonshot.cn/v1")
        self.max_retries = 3
        self.retry_delay = 2
        
        if not self.api_key:
            raise RuntimeError("未设置 KIMI_API_KEY")
    
    def create_client(self):
        return OpenAI(api_key=self.api_key, base_url=self.base_url)
    
    def process_pdf(self, pdf_path, prompt_path):
        try:
            client = self.create_client()
            
            file_object = client.files.create(
                file=Path(pdf_path), 
                purpose="file-extract"
            )
            
            file_content = client.files.content(file_id=file_object.id).text
            
            max_content_length = current_app.config.get('PDF_MAX_CONTENT_LENGTH', 100000)
            if len(file_content) > max_content_length:
                current_app.logger.info(f"PDF内容过长({len(file_content)}字符)，正在提取...")
                file_content = self._compress_content(file_content, max_content_length)
            
            prompt_content = Path(prompt_path).read_text(encoding="utf-8")
            
            messages = [{
                "role": "user",
                "content": f"请从以下文档中提取财务数据：\n\n{file_content}\n\n{prompt_content}",
            }]
            
            for attempt in range(self.max_retries):
                try:
                    completion = client.chat.completions.create(
                        model="kimi-k2-0711-preview",
                        messages=messages,
                        temperature=0.2,
                    )
                    break
                except Exception as e:
                    if "rate_limit" in str(e).lower() and attempt < self.max_retries - 1:
                        current_app.logger.warning(f"遇到速率限制，等待 {self.retry_delay} 秒后重试...")
                        time.sleep(self.retry_delay)
                        self.retry_delay *= 2
                    else:
                        raise e
            
            result_content = completion.choices[0].message.content
            return self._parse_result(result_content)
            
        except Exception as e:
            current_app.logger.error(f"处理PDF时发生错误: {str(e)}")
            return {'success': False, 'error': f'处理PDF时发生错误: {str(e)}'}
    
    def _compress_content(self, content, max_length):
        lines = content.split('\n')
        result_lines = []
        
        section_patterns = [
            r'第二节.*?公司.*?信息',
            r'第二节.*?概览',
            r'第二节.*?简介',
            r'二.*?公司.*?概况',
            r'二.*?基本.*?情况',
            r'第九节',
            r'九.*?债券',
            r'九.*?融资',
            r'九.*?信用',
            r'第十节',
            r'十.*?财务',
            r'十.*?评级',
            r'十.*?信用'
        ]
        
        financial_keywords = [
            '资产负债表', '利润表', '现金流量表', '股东权益',
            '流动比率', '速动比率', '资产回报率', '净利润率', '毛利率',
            '债务权益比', '资产周转率', '现金比率', '营业利润率',
            '总资产', '净利润', '营业收入', '负债', '权益',
            '现金流', '应收账款', '存货', '固定资产',
            '评级', '信用', 'Rating', 'Credit', 'AAA', 'AA', 'A', 'BBB', 'BB', 'B', 'CCC',
            '公司名称', '股票代码', '行业', '评级机构', '注册地址', '法定代表人',
            '主营业务', '经营范围', '统一社会信用代码'
        ]
        
        in_target_section = False
        
        for line in lines:
            line_stripped = line.strip()
            if not line_stripped:
                continue
            
            is_target_section_start = any(
                re.search(pattern, line_stripped, re.IGNORECASE) 
                for pattern in section_patterns
            )
            
            is_new_section = re.search(r'第.*?节|[一二三四五六七八九十]{1,2}[．、]', line_stripped)
            
            if is_target_section_start:
                in_target_section = True
                result_lines.append(line_stripped)
            elif in_target_section:
                if is_new_section and not is_target_section_start:
                    if re.search(r'第.*?节', line_stripped):
                        in_target_section = False
                    else:
                        result_lines.append(line_stripped)
                else:
                    result_lines.append(line_stripped)
            elif any(keyword in line_stripped for keyword in financial_keywords):
                result_lines.append(line_stripped)
        
        if not result_lines:
            for line in lines:
                line_stripped = line.strip()
                if line_stripped and any(keyword in line_stripped for keyword in financial_keywords):
                    result_lines.append(line_stripped)
        
        compressed = '\n'.join(result_lines)
        
        if len(compressed) > max_length:
            high_priority_keywords = [
                '评级', 'Rating', 'Credit', '信用',
                '公司名称', '股票代码', '注册地址',
                '流动比率', '速动比率', '净利润率', '资产回报率',
                'AAA', 'AA', 'BBB', 'BB', 'CCC'
            ]
            
            priority_lines = [line for line in result_lines 
                            if any(keyword in line for keyword in high_priority_keywords)]
            normal_lines = [line for line in result_lines 
                          if line not in priority_lines]
            
            final_lines = priority_lines[:]
            current_length = sum(len(line) for line in final_lines)
            
            for line in normal_lines:
                if current_length + len(line) + 1 < max_length:
                    final_lines.append(line)
                    current_length += len(line) + 1
                else:
                    break
            
            compressed = '\n'.join(final_lines)
            
            if len(compressed) > max_length:
                compressed = compressed[:max_length-100] + "\n...[内容已截断]"
        
        return compressed
    
    def _parse_result(self, result_content):
        try:
            if result_content.startswith('{') and result_content.endswith('}'):
                extracted_data = json.loads(result_content)
            else:
                json_match = re.search(r'\{.*\}', result_content, re.DOTALL)
                if json_match:
                    extracted_data = json.loads(json_match.group())
                else:
                    return {
                        'success': False,
                        'error': '无法解析API返回的数据格式',
                        'raw_response': result_content
                    }
            
            return {
                'success': True,
                'extracted_data': extracted_data.get('extracted_data', extracted_data),
                'raw_response': result_content
            }
            
        except json.JSONDecodeError as e:
            return {
                'success': False,
                'error': f'JSON解析错误: {str(e)}',
                'raw_response': result_content
            }
