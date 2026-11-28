
def markdown_to_blocks(markdown: str):
    blocks = []
    split_blocks = markdown.split('\n\n')
    for block in split_blocks:
        blocks.append(block.strip())
    return blocks

