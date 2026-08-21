#!/usr/bin/env python3
"""
Generate a professional PDF for the Master Tool & Skill List – Basic Curated Version
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, 
    PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime

# Output file
OUTPUT_PDF = "/home/workdir/artifacts/Master_Tool_Skill_List_Basic_Curated.pdf"

# Page setup
PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN = 0.6 * inch

def create_styles():
    styles = getSampleStyleSheet()
    
    # Title style
    styles.add(ParagraphStyle(
        name='MainTitle',
        parent=styles['Title'],
        fontSize=18,
        textColor=colors.HexColor('#1a365d'),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    ))
    
    # Subtitle
    styles.add(ParagraphStyle(
        name='Subtitle',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#4a5568'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica'
    ))
    
    # Section Header
    styles.add(ParagraphStyle(
        name='SectionHeader',
        parent=styles['Heading1'],
        fontSize=13,
        textColor=colors.HexColor('#2c5282'),
        spaceBefore=14,
        spaceAfter=8,
        fontName='Helvetica-Bold',
        borderPadding=4,
        leftIndent=0
    ))
    
    # Subsection / Note
    styles.add(ParagraphStyle(
        name='SubNote',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.HexColor('#2d3748'),
        spaceBefore=4,
        spaceAfter=6,
        fontName='Helvetica-Oblique',
        leftIndent=4
    ))
    
    # Body text
    styles.add(ParagraphStyle(
        name='CustomBody',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.HexColor('#1a202c'),
        spaceBefore=2,
        spaceAfter=4,
        fontName='Helvetica',
        leading=12
    ))
    
    # Table header style
    styles.add(ParagraphStyle(
        name='TableHeader',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.white,
        fontName='Helvetica-Bold',
        leading=10
    ))
    
    # Table cell style
    styles.add(ParagraphStyle(
        name='TableCell',
        parent=styles['Normal'],
        fontSize=7.5,
        textColor=colors.HexColor('#1a202c'),
        fontName='Helvetica',
        leading=9.5
    ))
    
    # Bullet style
    styles.add(ParagraphStyle(
        name='BulletText',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.HexColor('#2d3748'),
        leftIndent=12,
        spaceBefore=2,
        spaceAfter=2,
        fontName='Helvetica',
        bulletIndent=0,
        leading=11
    ))
    
    # Summary style
    styles.add(ParagraphStyle(
        name='SummaryItem',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.HexColor('#1a202c'),
        leftIndent=8,
        spaceBefore=3,
        spaceAfter=3,
        fontName='Helvetica'
    ))
    
    # Footer style
    styles.add(ParagraphStyle(
        name='Footer',
        parent=styles['Normal'],
        fontSize=7,
        textColor=colors.HexColor('#718096'),
        alignment=TA_CENTER
    ))
    
    return styles

def make_table(data, col_widths, styles):
    """Create a nicely styled table with wrapped Paragraphs"""
    # Convert all cells to Paragraphs for wrapping
    formatted_data = []
    for i, row in enumerate(data):
        formatted_row = []
        for cell in row:
            if i == 0:  # Header row
                formatted_row.append(Paragraph(str(cell), styles['TableHeader']))
            else:
                formatted_row.append(Paragraph(str(cell), styles['TableCell']))
        formatted_data.append(formatted_row)
    
    table = Table(formatted_data, colWidths=col_widths, repeatRows=1)
    
    table.setStyle(TableStyle([
        # Header
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5282')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 6),
        ('TOPPADDING', (0, 0), (-1, 0), 6),
        
        # Body
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f7fafc')),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor('#1a202c')),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 7.5),
        ('TOPPADDING', (0, 1), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        
        # Alternating row colors
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#f7fafc'), colors.white]),
        
        # Grid
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        
        # First column highlight
        ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#edf2f7')),
    ]))
    
    return table

def build_pdf():
    styles = create_styles()
    doc = SimpleDocTemplate(
        OUTPUT_PDF,
        pagesize=A4,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=0.7*inch,
        bottomMargin=0.6*inch
    )
    
    story = []
    
    # ========== TITLE SECTION ==========
    story.append(Paragraph("Master Tool &amp; Skill List", styles['MainTitle']))
    story.append(Paragraph("Basic Curated Version", styles['Subtitle']))
    story.append(Paragraph("Curated by CTO  •  May 2026  •  Local-First AI Agent Stack", styles['Subtitle']))
    
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#2c5282'), spaceAfter=10))
    
    # ========== CTO NOTES ==========
    story.append(Paragraph("CTO Notes on Curation", styles['SectionHeader']))
    
    notes = [
        "<b>Xiaomi edge layer:</b> Already present in prior versions. Explicitly confirmed and retained in the Edge section.",
        "<b>New alternatives added:</b> DeepSeek-V4 series (long-context MoE), Crawl4AI (local Firecrawl alternative), VS Code Agents (dev co-pilot), Qwen-Agent (Alibaba framework synergy).",
        "<b>Overall curation:</b> Stripped project-specific branding. Focused on core composable components for a local-first agent stack. Prioritized Hermes as brain, LiteLLM as central router, local Ollama inference on external drive, self-healing browser tools, and clean MCP integration points.",
        "<b>Philosophy:</b> Local-first where possible, minimal recurring cost, high composability, self-improving capabilities."
    ]
    
    for note in notes:
        story.append(Paragraph("• " + note, styles['BulletText']))
    
    story.append(Spacer(1, 8))
    
    # ========== SECTION 1: CORE AGENT FRAMEWORKS ==========
    story.append(Paragraph("1. Core Agent Frameworks &amp; Brains", styles['SectionHeader']))
    
    story.append(Paragraph(
        "<b>Claw Ecosystem Note:</b> The \"Claw\" family (OpenClaw and its forks) provides various agent frameworks. "
        "For our low-cost, local-first stack we primarily use <b>OpenClaw (OG)</b> as the core self-hosted automation engine. "
        "Other variants exist for specific needs (hosted, security-focused, ultra-light) but are deprioritized here unless needed.",
        styles['SubNote']
    ))
    
    # Core table
    core_data = [
        ["Tool / Framework", "Type", "Primary Role", "Status", "Notes / Integration"],
        ["Hermes Agent v0.12.0", "Self-improving multi-agent", "Main orchestrator + learning loop + Kanban", "Primary Brain", "Native multi-agent Kanban; strong MCP support"],
        ["OpenClaw (OG)", "Full agent framework", "Automation, posting, execution", "Core", "Good MCP compatibility; main Claw representative in stack"],
        ["DeerFlow 2.0", "Sandboxed super-agent", "Long-horizon research, coding, pipelines", "Heavy execution", "LangGraph-based; callable as sub-agent"],
        ["Browser-Harness", "Self-healing CDP browser", "Browser control with live self-editing", "Recommended", "Agent edits helpers.py; excellent with Hermes"],
        ["PydanticAI", "Type-safe framework", "Structured outputs & orchestration", "Supporting", "Useful for validation layers"],
        ["Qwen-Agent", "Alibaba agent framework", "Tool calling, code interpreter, browser", "Supporting", "Strong synergy with CoPaw ecosystem"],
        ["Accomplish.ai", "Desktop computer-use agent", "File, terminal, browser automation", "Supporting", "MCP filesystem + browser tools"],
    ]
    
    core_widths = [1.35*inch, 1.1*inch, 1.6*inch, 0.85*inch, 2.0*inch]
    story.append(make_table(core_data, core_widths, styles))
    
    story.append(Paragraph(
        "<b>Claw Variants (for reference):</b> KiloClaw (hosted/zero-ops), NanoClaw (security-first/isolated), "
        "PicoClaw/ZeroClaw/TinyClaw (ultra-light forks). These are available but not core to our minimal low-cost setup.",
        styles['SubNote']
    ))
    
    # ========== SECTION 2: LOCAL INFERENCE ==========
    story.append(Paragraph("2. Local Inference &amp; Models (External Drive Recommended)", styles['SectionHeader']))
    
    inference_data = [
        ["Model / Runtime", "Type", "Recommended Role", "Quant", "Status", "Notes"],
        ["Ollama (external drive)", "Local runtime", "All local inference", "—", "Base engine", "Point OLLAMA_MODELS to external SSD"],
        ["Qwen3.6-35B-A3B", "Sparse MoE", "Vision, agentic reasoning, multimodal", "~3B active", "Primary", "Excellent tool calling + multimodal"],
        ["Gemma 4b (E4B)", "Small dense", "Speed, routing, quick tasks", "4B-class", "Speed layer", "Fast and efficient"],
        ["DeepSeek-V4-Flash / Pro", "Long-context MoE", "Heavy synthesis, long multi-step", "V4-Flash", "Long-context", "Strong 1M context; watch for GGUF"],
        ["Gemma 4 (larger)", "Dense", "Tool calling, formatting", "Q4/Q5", "Supporting", "—"],
    ]
    
    inference_widths = [1.4*inch, 0.9*inch, 1.5*inch, 0.7*inch, 0.85*inch, 2.0*inch]
    story.append(make_table(inference_data, inference_widths, styles))
    
    story.append(Paragraph(
        "<b>Router Layer:</b> LiteLLM (self-hosted) recommended as the central gateway between agents and models "
        "(local first, with optional cloud fallbacks).",
        styles['SubNote']
    ))
    
    # ========== SECTION 3: ROUTERS ==========
    story.append(Paragraph("3. Routers &amp; Gateways", styles['SectionHeader']))
    
    router_data = [
        ["Tool", "Type", "Role", "Recommendation", "Notes"],
        ["LiteLLM (self-hosted)", "Proxy / Router", "Central intelligent routing, fallback, logging, budget", "Primary hub", "Best for hybrid local + cloud setups"],
        ["OpenRouter", "Aggregator", "Access to 300+ models", "Creative / testing fallback", "Pay-per-token"],
        ["Nvidia NIM", "Hosted (free tier)", "MiniMax M2.7, Kimi, GLM-5 (free credits)", "Free creative fallback", "Currently generous free tier"],
        ["Fireworks AI", "High-throughput", "Fast agentic workloads", "Optional", "—"],
    ]
    
    router_widths = [1.4*inch, 1.0*inch, 2.2*inch, 1.3*inch, 1.5*inch]
    story.append(make_table(router_data, router_widths, styles))
    
    # ========== SECTION 4: BROWSER & SCRAPING ==========
    story.append(Paragraph("4. Browser &amp; Scraping Tools", styles['SectionHeader']))
    
    browser_data = [
        ["Tool", "Type", "Role", "Recommendation", "Notes"],
        ["Browser-Harness", "Self-healing CDP", "Live self-editing browser automation", "Primary for complex tasks", "Agent writes missing functions itself"],
        ["MolmoWeb (Ai2)", "Screenshot visual", "Pixel-level visual browser control", "Strong visual layer", "Robust against UI changes"],
        ["Playwright", "Headless browser", "Structured automation & scraping", "Reliable base", "—"],
        ["Crawl4AI", "LLM-powered crawler", "Clean structured output from web", "Modern local alternative to Firecrawl", "Fully self-hosted option"],
        ["Firecrawl", "Web scraping API", "Structured Markdown/JSON from pages", "Supporting", "Self-hosted version available"],
    ]
    
    browser_widths = [1.3*inch, 1.1*inch, 1.9*inch, 1.5*inch, 1.6*inch]
    story.append(make_table(browser_data, browser_widths, styles))
    
    # ========== SECTION 5: VIDEO ==========
    story.append(Paragraph("5. Video &amp; Media Generation Tools", styles['SectionHeader']))
    
    video_data = [
        ["Tool", "Type", "Role", "Recommendation", "Notes"],
        ["ComfyUI + custom nodes", "Node-based workflow", "Local text/image-to-video, custom models", "Primary local engine", "Highly flexible; supports custom LoRAs"],
        ["CutClaw", "Agentic video editor", "Music-synced Shorts from raw footage", "Strong for editing", "Self-improving editing loop"],
        ["LTX-2.3", "Video generation", "Looping UGC video", "Supporting", "—"],
        ["HyperFrames", "HTML-native video", "Fast chat-driven video", "Supporting", "—"],
    ]
    
    video_widths = [1.5*inch, 1.1*inch, 2.0*inch, 1.2*inch, 1.6*inch]
    story.append(make_table(video_data, video_widths, styles))
    
    # ========== SECTION 6: AUTOMATION ==========
    story.append(Paragraph("6. Automation, Integration &amp; Utility Tools", styles['SectionHeader']))
    
    auto_data = [
        ["Tool", "Type", "Role", "Notes"],
        ["n8n (self-hosted)", "Workflow automation", "Triggers, funnels, orchestration glue", "Docker-friendly"],
        ["gws CLI", "Google Workspace CLI", "Drive, Sheets, Gmail, Calendar control", "Official Google tool"],
        ["ShopifySync", "E-comm utility", "Product & inventory sync", "Custom skill example"],
    ]
    
    auto_widths = [1.4*inch, 1.3*inch, 2.5*inch, 2.2*inch]
    story.append(make_table(auto_data, auto_widths, styles))
    
    # ========== SECTION 7: EDGE ==========
    story.append(Paragraph("7. Edge / On-Device Layer", styles['SectionHeader']))
    
    edge_data = [
        ["Platform", "Recommended Models", "Role", "Status"],
        ["Xiaomi (Android)", "Bonsai 8B, Qwen 3.5 Flash", "On-device inference, field tasks", "Active"],
        ["iPhone", "Bonsai 8B", "High-speed on-device", "Active"],
    ]
    
    edge_widths = [1.3*inch, 2.2*inch, 2.0*inch, 1.0*inch]
    story.append(make_table(edge_data, edge_widths, styles))
    
    story.append(Paragraph(
        "<b>Note:</b> Xiaomi edge layer has been included and confirmed.",
        styles['SubNote']
    ))
    
    # ========== SECTION 8: MEMORY ==========
    story.append(Paragraph("8. Memory &amp; Knowledge Tools", styles['SectionHeader']))
    
    memory_data = [
        ["Tool", "Type", "Role", "Notes"],
        ["Obsidian + MCP", "Knowledge graph", "Long-term memory + graph", "Primary"],
        ["Custom Karpathy-style KB", "External brain", "Structured ingest/query/lint pipeline", "Works well with Hermes curator loop"],
    ]
    
    memory_widths = [1.6*inch, 1.2*inch, 2.2*inch, 2.4*inch]
    story.append(make_table(memory_data, memory_widths, styles))
    
    # ========== SECTION 9: DEVELOPMENT ==========
    story.append(Paragraph("9. Development &amp; IDE Tools", styles['SectionHeader']))
    
    dev_data = [
        ["Tool", "Type", "Role", "Notes"],
        ["VS Code Agents", "IDE-native agent", "Coding, refactoring, workflow building", "Excellent local Ollama backend support"],
        ["LM Studio", "Desktop GUI", "Easy model management & local server", "Useful for quick testing"],
    ]
    
    dev_widths = [1.4*inch, 1.2*inch, 2.4*inch, 2.4*inch]
    story.append(make_table(dev_data, dev_widths, styles))
    
    # ========== SUMMARY ==========
    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#2c5282'), spaceBefore=4, spaceAfter=8))
    
    story.append(Paragraph("Summary Recommendation (as CTO)", styles['SectionHeader']))
    
    summary_items = [
        "<b>Brain:</b> Hermes v0.12 (multi-agent capable)",
        "<b>Router:</b> LiteLLM (self-hosted)",
        "<b>Inference:</b> Local Ollama (Qwen3.6-35B-A3B primary + Gemma 4b for speed) on external drive",
        "<b>Browser:</b> Browser-Harness + MolmoWeb",
        "<b>Video:</b> ComfyUI ecosystem + CutClaw",
        "<b>Automation:</b> n8n + gws CLI",
        "<b>Edge:</b> Xiaomi + iPhone supported",
    ]
    
    for item in summary_items:
        story.append(Paragraph("• " + item, styles['SummaryItem']))
    
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "This basic curated list focuses on the core building blocks discussed. All components are chosen for local operation where feasible, "
        "high composability via MCP/LiteLLM, and practical agentic workflows.",
        styles['CustomBody']
    ))
    
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "<i>Full source file: /home/workdir/artifacts/Master_Tool_Skill_List_Basic_Curated.md</i>",
        styles['Footer']
    ))
    
    # Build PDF
    doc.build(story)
    print(f"PDF created successfully: {OUTPUT_PDF}")

if __name__ == "__main__":
    build_pdf()