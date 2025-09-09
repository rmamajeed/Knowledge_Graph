# Architecture Diagrams

## Files Created
1. **architecture_diagram_1.mmd** - Complete PDF Agent RAG System Architecture
2. **architecture_diagram_2_comparison.mmd** - PRD Phase 1 Plan vs Actual Implementation Comparison

## How to View These Diagrams

### Option 1: Online Mermaid Editor
1. Visit https://mermaid.live/
2. Copy the content from any .mmd file
3. Paste it into the editor
4. The diagram will render automatically
5. You can export as PNG, SVG, or PDF

### Option 2: VSCode Extension
1. Install "Mermaid Preview" or "Markdown Preview Mermaid Support" extension
2. Open the .mmd file in VSCode
3. Right-click and select "Preview" or use the preview button
4. The diagram will render in the preview pane

### Option 3: Convert to Images using CLI
```bash
# Install mermaid-cli globally
npm install -g @mermaid-js/mermaid-cli

# Convert to PNG
mmdc -i architecture_diagram_1.mmd -o architecture_diagram_1.png
mmdc -i architecture_diagram_2_comparison.mmd -o architecture_diagram_2_comparison.png

# Convert to SVG (better quality)
mmdc -i architecture_diagram_1.mmd -o architecture_diagram_1.svg
mmdc -i architecture_diagram_2_comparison.mmd -o architecture_diagram_2_comparison.svg
```

### Option 4: GitHub/GitLab
If you push these files to GitHub or GitLab, they will automatically render Mermaid diagrams in:
- README files with ```mermaid code blocks
- .mmd files (GitHub supports direct rendering)

### Option 5: Include in Markdown
You can include these in any markdown file:

```markdown
# My Documentation

## Architecture

```mermaid
[paste content from .mmd file here]
```
```

## Diagram Descriptions

### Diagram 1: PDF Agent RAG System Architecture
Shows the complete technical architecture including:
- Core components (Google ADK Agent, PDFRAGTool)
- LangChain components (loaders, splitters, embeddings)
- Storage layer (ChromaDB, file system)
- Configuration files
- Exposed tools (4 functions)
- Data flow between components

### Diagram 2: PRD vs Implementation Comparison
Compares:
- Left side: Original PRD Phase 1 plan
- Right side: Actual implementation
- Bottom: Alignment status showing 100% completion
- Visual confirmation that all planned features were implemented plus additional enhancements 