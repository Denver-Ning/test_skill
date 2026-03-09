#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
XMind JSON to Excel Test Case Converter

This script converts XMind mind maps (JSON format) to Excel test case format.
Supports XMind 2020/2021 versions.
"""

import zipfile
import json
import csv
import sys
import os
from typing import List, Dict, Optional
import re


class TestCase:
    """Represents a test case."""

    def __init__(self):
        self.module: str = ""
        self.feature: str = ""
        self.case_id: str = ""
        self.title: str = ""
        self.priority: str = "P1"
        self.precondition: str = ""
        self.steps: List[str] = []
        self.expected: str = ""
        self.note: str = ""

    def to_dict(self) -> Dict[str, str]:
        """Convert to dictionary for CSV export."""
        return {
            "模块": self.module,
            "测试步骤": self.title
        }


class XMindJSONParser:
    """Parser for XMind JSON files."""

    PRIORITY_MAPPING = {
        "P0": ["P0", "高", "高优先级", "High", "Critical", "🔴"],
        "P1": ["P1", "中", "中优先级", "Medium", "Normal", "🟡"],
        "P2": ["P2", "低", "低优先级", "Low", "🟢"]
    }

    def __init__(self, xmind_file: str):
        self.xmind_file = xmind_file
        self.test_cases: List[TestCase] = []
        self.case_counter = 1

    def parse(self) -> List[TestCase]:
        """Parse XMind file and extract test cases."""
        try:
            # Extract content.json from XMind file
            with zipfile.ZipFile(self.xmind_file, 'r') as zip_ref:
                # Try JSON format first (XMind 2020+)
                if 'content.json' in zip_ref.namelist():
                    content = zip_ref.read('content.json')
                    data = json.loads(content)
                else:
                    raise ValueError("No content.json found in XMind file")

            # Parse the JSON structure
            if isinstance(data, list) and len(data) > 0:
                sheet = data[0]
                root_topic = sheet.get('rootTopic')

                if not root_topic:
                    raise ValueError("No rootTopic found in XMind file")

                # Extract test cases from the tree
                self._extract_test_cases(root_topic)

            return self.test_cases

        except Exception as e:
            print(f"Error parsing XMind file: {e}", file=sys.stderr)
            import traceback
            traceback.print_exc()
            return []

    def _extract_test_cases(self, root_topic: Dict):
        """Extract test cases from the root topic."""
        # Get children of root topic (level 1 - modules)
        children = root_topic.get('children', {})
        attached = children.get('attached', [])

        for module_node in attached:
            self._process_module(module_node)

    def _process_module(self, module_node: Dict):
        """Process module node (level 1)."""
        module_name = module_node.get('title', '')

        children = module_node.get('children', {})
        attached = children.get('attached', [])

        for feature_node in attached:
            self._process_feature(module_name, feature_node)

    def _process_feature(self, module_name: str, feature_node: Dict):
        """Process feature node (level 2)."""
        feature_name = feature_node.get('title', '')

        children = feature_node.get('children', {})
        attached = children.get('attached', [])

        for case_node in attached:
            self._process_case(module_name, feature_name, case_node)

    def _process_case(self, module_name: str, feature_name: str, case_node: Dict):
        """Process test case node (level 3)."""
        test_case = TestCase()
        test_case.module = module_name
        test_case.feature = feature_name
        test_case.case_id = f"TC{self.case_counter:03d}"

        # Parse title - may contain steps and expected results
        title = case_node.get('title', '')
        test_case.title = self._extract_title(title)
        test_case.priority = self._extract_priority(case_node)

        # Extract steps and expected from title
        steps, expected = self._parse_title_content(title)
        test_case.steps = steps if steps else [test_case.title]
        test_case.expected = expected if expected else "符合预期"

        # Get notes if any
        notes = case_node.get('notes')
        if notes:
            plain = notes.get('plain', {})
            if isinstance(plain, dict):
                test_case.note = plain.get('content', '')
            elif isinstance(plain, str):
                test_case.note = plain

        self.test_cases.append(test_case)
        self.case_counter += 1

    def _extract_title(self, title: str) -> str:
        """Extract clean title from full text."""
        # If title contains "：" split and take first part
        if "：" in title:
            return title.split("：")[0].strip()
        elif ":" in title:
            return title.split(":")[0].strip()
        return title

    def _parse_title_content(self, title: str) -> tuple:
        """Parse title to extract steps and expected results."""
        steps = []
        expected = ""

        # Check if title contains detailed content after "："
        if "：" in title or ":" in title:
            parts = re.split(r'[：:]', title, 1)
            if len(parts) > 1:
                content = parts[1].strip()

                # Split by common delimiters
                sentences = re.split(r'[，,；;。]', content)

                # Identify steps and expected
                for sentence in sentences:
                    sentence = sentence.strip()
                    if not sentence:
                        continue

                    # Check if it's an expected result
                    if any(keyword in sentence for keyword in ["显示", "提示", "跳转", "成功", "失败", "返回"]):
                        expected = sentence
                    else:
                        steps.append(sentence)

        return steps, expected

    def _extract_priority(self, node: Dict) -> str:
        """Extract priority from node."""
        title = node.get('title', '')

        # Check title for priority keywords
        for priority, keywords in self.PRIORITY_MAPPING.items():
            for keyword in keywords:
                if keyword in title:
                    return priority

        # Check labels if available
        labels = node.get('labels', [])
        for label in labels:
            for priority, keywords in self.PRIORITY_MAPPING.items():
                if label in keywords:
                    return priority

        return "P1"


class ExcelExporter:
    """Exporter for test cases to CSV/Excel format."""

    HEADERS = ["模块", "测试步骤"]

    @staticmethod
    def export_to_csv(test_cases: List[TestCase], output_file: str):
        """Export test cases to CSV file."""
        try:
            with open(output_file, 'w', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=ExcelExporter.HEADERS)
                writer.writeheader()

                for test_case in test_cases:
                    writer.writerow(test_case.to_dict())

            print(f"Successfully exported {len(test_cases)} test cases to {output_file}")

        except Exception as e:
            print(f"Error exporting to CSV: {e}", file=sys.stderr)


def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python xmind_json_parser.py <xmind_file> [output_file]")
        print("Example: python xmind_json_parser.py testcases.xmind testcases.csv")
        sys.exit(1)

    xmind_file = sys.argv[1]

    # Check if file exists
    if not os.path.exists(xmind_file):
        print(f"Error: File '{xmind_file}' not found", file=sys.stderr)
        sys.exit(1)

    # Determine output file
    if len(sys.argv) >= 3:
        output_file = sys.argv[2]
    else:
        base_name = os.path.splitext(xmind_file)[0]
        output_file = f"{base_name}.csv"

    # Parse XMind file
    print(f"Parsing XMind file: {xmind_file}")
    parser = XMindJSONParser(xmind_file)
    test_cases = parser.parse()

    if not test_cases:
        print("No test cases found or parsing failed", file=sys.stderr)
        sys.exit(1)

    print(f"Found {len(test_cases)} test cases")

    # Export to CSV
    ExcelExporter.export_to_csv(test_cases, output_file)


if __name__ == "__main__":
    main()
