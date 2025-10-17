#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Met代币空投批量查询工具
从address.txt文件中读取地址，批量查询空投分配数据
"""

import requests
import json
import time
import csv
from typing import Dict, List, Optional
import sys
import os


class MetAirdropChecker:
    """Met代币空投查询器"""
    
    def __init__(self):
        self.api_url = "https://nft-distribution-api.meteora.ag/breakdown/"
        self.addresses_file = "address.txt"
        self.results = []
        
    def read_addresses(self) -> List[str]:
        """从address.txt文件中读取地址列表"""
        addresses = []
        
        if not os.path.exists(self.addresses_file):
            print(f"错误: 找不到文件 {self.addresses_file}")
            print("请创建address.txt文件并添加要查询的地址，每行一个地址")
            return addresses
            
        try:
            with open(self.addresses_file, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    # 跳过空行和注释行
                    if line and not line.startswith('#'):
                        addresses.append(line)
                        print(f"读取地址 {line_num}: {line}")
        except Exception as e:
            print(f"读取地址文件时出错: {e}")
            
        return addresses
    
    def check_airdrop(self, address: str) -> Optional[Dict]:
        """查询单个地址的空投数据"""
        url = f"{self.api_url}{address}"
        
        try:
            print(f"正在查询地址: {address}")
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            return data
            
        except requests.exceptions.RequestException as e:
            print(f"查询地址 {address} 时出错: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"解析地址 {address} 的响应数据时出错: {e}")
            return None
        except Exception as e:
            print(f"处理地址 {address} 时发生未知错误: {e}")
            return None
    
    def process_addresses(self, addresses: List[str], delay: float = 1.0):
        """批量处理地址查询"""
        print(f"\n开始批量查询 {len(addresses)} 个地址...")
        print("=" * 60)
        
        for i, address in enumerate(addresses, 1):
            print(f"\n[{i}/{len(addresses)}] 查询地址: {address}")
            
            result = self.check_airdrop(address)
            
            if result:
                allocation_amount = result.get('allocationAmount', 0)
                registered = result.get('registered', False)
                
                print(f"  ✓ 注册状态: {'已注册' if registered else '未注册'}")
                print(f"  ✓ 分配数量: {allocation_amount} MET")
                
                # 保存结果
                self.results.append({
                    'address': address,
                    'allocationAmount': allocation_amount,
                    'registered': registered,
                    'raw_data': result
                })
            else:
                print(f"  ✗ 查询失败")
                self.results.append({
                    'address': address,
                    'allocationAmount': 0,
                    'registered': False,
                    'raw_data': None
                })
            
            # 添加延迟避免请求过于频繁
            if i < len(addresses):
                print(f"  等待 {delay} 秒...")
                time.sleep(delay)
    
    def print_summary(self):
        """打印查询结果摘要"""
        print("\n" + "=" * 60)
        print("查询结果摘要")
        print("=" * 60)
        
        total_addresses = len(self.results)
        registered_count = sum(1 for r in self.results if r['registered'])
        total_allocation = sum(r['allocationAmount'] for r in self.results)
        
        print(f"总地址数: {total_addresses}")
        print(f"已注册地址数: {registered_count}")
        print(f"未注册地址数: {total_addresses - registered_count}")
        print(f"总分配数量: {total_allocation:.6f} MET")
        
        print("\n详细结果:")
        print("-" * 60)
        for result in self.results:
            status = "已注册" if result['registered'] else "未注册"
            print(f"地址: {result['address']}")
            print(f"  状态: {status}")
            print(f"  分配数量: {result['allocationAmount']} MET")
            print()
    
    def save_results(self, filename: str = "airdrop_results.json"):
        """保存查询结果到JSON文件"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, ensure_ascii=False, indent=2)
            print(f"结果已保存到: {filename}")
        except Exception as e:
            print(f"保存结果时出错: {e}")
    
    def save_csv(self, filename: str = "airdrop_results.csv"):
        """保存查询结果到CSV文件，只包含地址和空投数量"""
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                # 写入表头
                writer.writerow(['地址', '空投数量(MET)'])
                # 写入数据
                for result in self.results:
                    writer.writerow([result['address'], result['allocationAmount']])
            print(f"CSV结果已保存到: {filename}")
        except Exception as e:
            print(f"保存CSV结果时出错: {e}")
    
    def run(self):
        """运行主程序"""
        print("Met代币空投批量查询工具")
        print("=" * 40)
        
        # 读取地址
        addresses = self.read_addresses()
        
        if not addresses:
            print("没有找到有效的地址，程序退出")
            return
        
        print(f"\n找到 {len(addresses)} 个地址")
        
        # 批量查询
        self.process_addresses(addresses)
        
        # 显示结果
        self.print_summary()
        
        # 保存结果
        self.save_results()
        self.save_csv()


def main():
    """主函数"""
    try:
        checker = MetAirdropChecker()
        checker.run()
    except KeyboardInterrupt:
        print("\n\n程序被用户中断")
    except Exception as e:
        print(f"\n程序运行时出错: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
