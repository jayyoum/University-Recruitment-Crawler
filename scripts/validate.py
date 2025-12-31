#!/usr/bin/env python3
"""
Validate crawl results against schema
"""
import argparse
import json
import logging
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))


def setup_logging():
    """Setup logging."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def validate_file(json_file: Path, schema_path: Path = None) -> bool:
    """
    Validate a JSON file against the output schema.
    
    Args:
        json_file: Path to JSON file to validate
        schema_path: Optional path to schema file
    
    Returns:
        True if valid, False otherwise
    """
    logger = logging.getLogger(__name__)
    
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        logger.error(f"Error reading {json_file}: {e}")
        return False
    
    # Basic validation
    if not isinstance(data, list):
        logger.error(f"{json_file.name}: Data must be a list")
        return False
    
    required_fields = ["university", "subject", "link", "writeDate"]
    errors = []
    warnings = []
    
    for i, item in enumerate(data):
        if not isinstance(item, dict):
            errors.append(f"Item {i}: Not a dictionary")
            continue
        
        # Check required fields
        for field in required_fields:
            if field not in item:
                errors.append(f"Item {i}: Missing required field '{field}'")
        
        # Validate link format
        if "link" in item:
            link = item["link"]
            if link != "UNKNOWN" and not link.startswith(("http://", "https://")):
                warnings.append(f"Item {i}: Invalid link format: {link}")
    
    if errors:
        logger.error(f"{json_file.name}: Validation errors:")
        for error in errors:
            logger.error(f"  - {error}")
        return False
    
    if warnings:
        logger.warning(f"{json_file.name}: Validation warnings:")
        for warning in warnings:
            logger.warning(f"  - {warning}")
    
    logger.info(f"{json_file.name}: Valid ({len(data)} items)")
    return True


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Validate crawl results"
    )
    parser.add_argument(
        "files",
        nargs="+",
        type=Path,
        help="JSON files to validate"
    )
    parser.add_argument(
        "--schema",
        type=Path,
        help="Path to schema file (optional)"
    )
    parser.add_argument(
        "--dir",
        type=Path,
        help="Validate all JSON files in directory"
    )
    
    args = parser.parse_args()
    
    setup_logging()
    logger = logging.getLogger(__name__)
    
    files_to_validate = []
    
    if args.dir:
        files_to_validate.extend(args.dir.glob("*.json"))
    else:
        files_to_validate.extend(args.files)
    
    if not files_to_validate:
        logger.error("No files to validate")
        return 1
    
    schema_path = args.schema
    if schema_path is None:
        schema_path = Path(__file__).parent.parent / "configs" / "output_schema.json"
    
    results = []
    for json_file in files_to_validate:
        if not json_file.exists():
            logger.warning(f"File not found: {json_file}")
            continue
        valid = validate_file(json_file, schema_path)
        results.append(valid)
    
    successful = sum(1 for v in results if v)
    total = len(results)
    logger.info(f"Validation complete: {successful}/{total} files valid")
    
    return 0 if successful == total else 1


if __name__ == "__main__":
    sys.exit(main())

