from __future__ import annotations

from pathlib import Path
import json

BUSINESS_MODELS = [
    {
        "category": "E-commerce",
        "valueProposition": "Browser-first storefronts enable rich merchandising, real-time personalization, and frictionless checkout across devices.",
        "monetizationNotes": [
            "Primary revenue from direct product sales, bundling, and limited-time drops.",
            "Ancillary income via loyalty perks, cross-sells, and post-purchase services."
        ],
        "examples": [
            {
                "title": "DTC Lifestyle Boutique",
                "summary": "Curated apparel and home goods with storytelling product detail pages and social proof.",
                "targetUsers": "Design-conscious shoppers browsing on mobile and desktop.",
                "uiConsiderations": [
                    {
                        "label": "Adaptive Merchandising Grid",
                        "details": "CSS grid with minmax columns keeps cards legible on phones while supporting hover reveals on desktop."
                    },
                    {
                        "label": "Accessible Media Galleries",
                        "details": "Keyboard-friendly carousels, alt text for lookbook imagery, and reduced-motion variants for hero videos."
                    },
                    {
                        "label": "Trust-rich Checkout",
                        "details": "Sticky order summary, express pay buttons, and focus-managed validation keep flows fast and inclusive."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Smart Fit Quiz",
                        "description": "Size recommendation wizard with ARIA live updates and profile persistence."
                    },
                    {
                        "label": "Dynamic Filtering",
                        "description": "Facet filters with chip indicators, accessible toggles, and instant feedback animations."
                    },
                    {
                        "label": "Wishlist Micro-interactions",
                        "description": "Animated save buttons respecting reduced motion settings with toast confirmations."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Product Discovery",
                        "steps": [
                            "Land on hero highlighting seasonal collection",
                            "Apply filters and compare products with sticky info panels",
                            "Open product detail page with reviews and rich media"
                        ]
                    },
                    {
                        "name": "Checkout Completion",
                        "steps": [
                            "Add to cart and review contextual upsells",
                            "Enter shipping details with inline validation",
                            "Confirm payment and receive animated receipt"
                        ]
                    }
                ]
            },
            {
                "title": "Digital Goods Marketplace",
                "summary": "Instant delivery of templates, audio, and design kits with simple licensing controls.",
                "targetUsers": "Creatives and marketers needing ready-made digital assets.",
                "uiConsiderations": [
                    {
                        "label": "Preview-first Catalog",
                        "details": "Hover/tap previews fallback to modal playback with captions and keyboard controls."
                    },
                    {
                        "label": "License Clarity",
                        "details": "Responsive comparison table collapses into accordions on small screens."
                    },
                    {
                        "label": "Performance Budget",
                        "details": "Use Next.js image optimization and streaming rendering to keep LCP under two seconds."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "License Selector",
                        "description": "Radio group updating pricing summary with subtle micro-animations."
                    },
                    {
                        "label": "Instant Download Locker",
                        "description": "Dashboard listing purchases, checksum verification, and usage limits."
                    },
                    {
                        "label": "Rating Prompt",
                        "description": "Post-download feedback modal with accessible rating widget and skip affordance."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Asset Purchase",
                        "steps": [
                            "Search by keyword or filter by file type",
                            "Preview asset and select license tier",
                            "Checkout and access download instantly"
                        ]
                    },
                    {
                        "name": "Library Management",
                        "steps": [
                            "Sign into account dashboard",
                            "Sort assets by usage or category",
                            "Regenerate receipts or invite collaborators"
                        ]
                    }
                ]
            },
            {
                "title": "Subscription Box Configurator",
                "summary": "Hybrid commerce and subscription flow that lets shoppers personalize recurring deliveries.",
                "targetUsers": "Busy consumers wanting curated, automated shipments.",
                "uiConsiderations": [
                    {
                        "label": "Stepwise Configurator",
                        "details": "Accessible stepper with autosave, progress indicator, and skip links for power users."
                    },
                    {
                        "label": "Responsive Dashboards",
                        "details": "Card-based shipment timeline collapses into swipeable stack for mobile."
                    },
                    {
                        "label": "Accessible Forms",
                        "details": "Descriptive labels, error summaries, and input masking for payment fields."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Personalization Quiz",
                        "description": "Image-driven choices with keyboard navigation and instant preference summaries."
                    },
                    {
                        "label": "Delivery Calendar",
                        "description": "Keyboard navigable picker with timezone awareness and skip/pause controls."
                    },
                    {
                        "label": "Plan Management",
                        "description": "Self-service pause, swap, and add-on flows with confirmation banners."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Plan Onboarding",
                        "steps": [
                            "Complete lifestyle quiz",
                            "Review recommended box configuration",
                            "Confirm cadence and payment details"
                        ]
                    },
                    {
                        "name": "Subscription Management",
                        "steps": [
                            "Log into responsive dashboard",
                            "Adjust delivery date or add one-time products",
                            "Save changes with undo option"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Software as a Service (SaaS)",
        "valueProposition": "Browser-native SaaS platforms support collaborative workflows, live data, and recurring billing at scale.",
        "monetizationNotes": [
            "Tiered pricing aligned to seats, features, or usage unlocks expansion revenue.",
            "Integrations, add-ons, and marketplaces introduce new paid touchpoints."
        ],
        "examples": [
            {
                "title": "Collaborative Project Suite",
                "summary": "Multiplayer workspaces combining kanban boards, docs, and automation.",
                "targetUsers": "Product and operations teams coordinating distributed projects.",
                "uiConsiderations": [
                    {
                        "label": "Responsive Split Panels",
                        "details": "Resizable columns collapse into stacked cards with accessible drag-and-drop."
                    },
                    {
                        "label": "Shortcut Discoverability",
                        "details": "Command palette, focus rings, and ARIA live regions for board updates."
                    },
                    {
                        "label": "Skeleton Loading",
                        "details": "Optimistic placeholders maintain perceived speed on slower networks."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Automation Builder",
                        "description": "Node-based flow designer with zoom controls, inline validation, and history."
                    },
                    {
                        "label": "Presence Indicators",
                        "description": "Realtime avatars, typing indicators, and comment mentions for collaboration."
                    },
                    {
                        "label": "Template Library",
                        "description": "Searchable templates with preview, tagging, and one-click duplication."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Workspace Kickoff",
                        "steps": [
                            "Create workspace via guided wizard",
                            "Invite teammates and assign permissions",
                            "Select template and customize columns"
                        ]
                    },
                    {
                        "name": "Task Lifecycle",
                        "steps": [
                            "Draft task with rich text and attachments",
                            "Progress status with automation triggers",
                            "Archive task and review analytics"
                        ]
                    }
                ]
            },
            {
                "title": "Revenue Analytics Dashboard",
                "summary": "Unified metrics, anomaly detection, and narrative insights with exportable reports.",
                "targetUsers": "Marketing and finance leaders monitoring subscription revenue.",
                "uiConsiderations": [
                    {
                        "label": "Data Density Controls",
                        "details": "Toggle between table and chart modes, ensuring accessible legends and tooltips."
                    },
                    {
                        "label": "Performance Strategy",
                        "details": "Use incremental static regeneration and caching to keep navigation snappy."
                    },
                    {
                        "label": "Visual Hierarchy",
                        "details": "Clear typographic scale separates KPIs, trends, and callouts."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Alert Builder",
                        "description": "Stepper with threshold sliders, preview charts, and channel preferences."
                    },
                    {
                        "label": "Scenario Planner",
                        "description": "Model revenue impacts with sliders and export comparison reports."
                    },
                    {
                        "label": "Collaboration Mode",
                        "description": "Commenting with @mentions, task assignment, and resolved states."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "KPI Monitoring",
                        "steps": [
                            "Pin metrics to personalized dashboard",
                            "Configure alerts for anomalies",
                            "Review weekly digest summarizing insights"
                        ]
                    },
                    {
                        "name": "Report Publishing",
                        "steps": [
                            "Assemble widgets and narrative context",
                            "Share link with stakeholder permissions",
                            "Export accessible PDF with alt text"
                        ]
                    }
                ]
            },
            {
                "title": "Support Operations Platform",
                "summary": "Omnichannel inbox with AI suggestions, knowledge base authoring, and SLA tracking.",
                "targetUsers": "Customer support teams managing tickets across chat, email, and voice.",
                "uiConsiderations": [
                    {
                        "label": "Inbox Hierarchy",
                        "details": "Primary list uses high-contrast focus states, secondary context panes collapse on mobile."
                    },
                    {
                        "label": "Assistive Semantics",
                        "details": "Role=log conversation timeline, descriptive headers, and screen reader cues for updates."
                    },
                    {
                        "label": "Loading Boundaries",
                        "details": "Skeleton threads and optimistic updates avoid jarring refreshes."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Unified Inbox",
                        "description": "Tab group for channels, canned replies, and sentiment indicators."
                    },
                    {
                        "label": "Knowledge Base Editor",
                        "description": "Block-based editor with instant preview, SEO hints, and accessibility checks."
                    },
                    {
                        "label": "Performance Analytics",
                        "description": "SLA dashboard with filters, benchmarking, and export options."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Ticket Resolution",
                        "steps": [
                            "Prioritize queue using urgency tags",
                            "Collaborate with teammates via internal notes",
                            "Resolve ticket and trigger satisfaction survey"
                        ]
                    },
                    {
                        "name": "Article Publishing",
                        "steps": [
                            "Draft article and run accessibility checks",
                            "Publish with version control",
                            "Promote article through automated suggestions"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Content Creation",
        "valueProposition": "Browser publishing empowers interactive storytelling, personalization, and monetization without native installs.",
        "monetizationNotes": [
            "Combine advertising, sponsorships, memberships, and digital products.",
            "Grow lifetime value through newsletters, recommendations, and community features."
        ],
        "examples": [
            {
                "title": "Interactive Editorial Hub",
                "summary": "Long-form stories blending multimedia, data visualizations, and contextual CTAs.",
                "targetUsers": "Media teams telling immersive stories across devices.",
                "uiConsiderations": [
                    {
                        "label": "Fluid Typography",
                        "details": "Clamp-based type scales ensure optimal reading width on any screen."
                    },
                    {
                        "label": "Accessible Media",
                        "details": "Captions, transcripts, and descriptive summaries accompany all multimedia."
                    },
                    {
                        "label": "Scroll Treatments",
                        "details": "Micro-interactions triggered by scroll depth with reduced-motion fallbacks."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Story Navigator",
                        "description": "Sticky chapter index enabling keyboard shortcuts between sections."
                    },
                    {
                        "label": "Reader Personalization",
                        "description": "Controls for font size, theme, and line spacing persisted to local storage."
                    },
                    {
                        "label": "Membership Upsell",
                        "description": "Meter-aware paywall surfaces benefits with accessible modal or inline banner."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Story Consumption",
                        "steps": [
                            "Browse curated hero or topic feed",
                            "Engage with multimedia sections and polls",
                            "Share or save article via accessible action bar"
                        ]
                    },
                    {
                        "name": "Newsletter Signup",
                        "steps": [
                            "Encounter inline call-to-action",
                            "Submit minimal form with progressive profiling",
                            "Confirm opt-in through email verification"
                        ]
                    }
                ]
            },
            {
                "title": "Creator Portfolio System",
                "summary": "Personal brand site featuring case studies, services, and lead capture workflows.",
                "targetUsers": "Freelancers and agencies showcasing work to land new clients.",
                "uiConsiderations": [
                    {
                        "label": "Responsive Grid",
                        "details": "Masonry layout reflows into stacked cards with persistent filtering for mobile."
                    },
                    {
                        "label": "Performance",
                        "details": "Lazy-load rich media and prefetch project detail routes for instant navigation."
                    },
                    {
                        "label": "Accessible Lead Forms",
                        "details": "Descriptive labels, input grouping, and success confirmations with focus management."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Case Study Viewer",
                        "description": "Modal storytelling with timeline navigation, testimonials, and analytics."
                    },
                    {
                        "label": "Lead Magnet Download",
                        "description": "Gated resources with consent management and automated follow-up."
                    },
                    {
                        "label": "Testimonial Slider",
                        "description": "Auto-rotating quotes supporting manual controls and pause states."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Project Exploration",
                        "steps": [
                            "Filter portfolio by industry",
                            "Scan summary cards and preview highlights",
                            "Open detailed case study with multimedia"
                        ]
                    },
                    {
                        "name": "Lead Capture",
                        "steps": [
                            "Activate contact CTA",
                            "Submit project requirements via accessible form",
                            "Receive confirmation with scheduling link"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Lead Generation",
        "valueProposition": "High-converting web funnels educate, qualify, and route prospects to sales through interactive experiences.",
        "monetizationNotes": [
            "Revenue depends on conversion volume, lead quality, and downstream deal velocity.",
            "Testing personalization, messaging, and offers continuously improves ROI."
        ],
        "examples": [
            {
                "title": "Enterprise SaaS Funnel",
                "summary": "Conversion-focused landing experience pushing prospects to request demos or trials.",
                "targetUsers": "B2B marketers targeting decision makers with complex products.",
                "uiConsiderations": [
                    {
                        "label": "Above-the-fold Clarity",
                        "details": "Concise headline hierarchy with high-contrast CTA buttons and supporting proof."
                    },
                    {
                        "label": "Responsive Storyline",
                        "details": "Stacked sections reorder logically on mobile with sticky CTA bar."
                    },
                    {
                        "label": "Accessible Forms",
                        "details": "Descriptive labels, inline validation, and aria-live error summaries."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "ROI Calculator",
                        "description": "Interactive sliders surface savings with polite live region updates."
                    },
                    {
                        "label": "Demo Scheduler",
                        "description": "Embedded booking widget with timezone detection and ICS export."
                    },
                    {
                        "label": "Social Proof Carousel",
                        "description": "Rotating testimonials with manual controls and analytic instrumentation."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Lead Capture",
                        "steps": [
                            "Complete optimized hero form",
                            "Route data to CRM with enrichment",
                            "Display thank-you state with calendar CTA"
                        ]
                    },
                    {
                        "name": "Nurture Loop",
                        "steps": [
                            "Download gated resource",
                            "Receive personalized nurture sequence",
                            "Return via retargeting ad to request proposal"
                        ]
                    }
                ]
            },
            {
                "title": "Financial Calculator Microsite",
                "summary": "Educational calculators with scenario comparisons feeding advisor lead forms.",
                "targetUsers": "Financial institutions qualifying prospects for mortgages or investments.",
                "uiConsiderations": [
                    {
                        "label": "Data Visualization",
                        "details": "Responsive charts with textual equivalents and accessible legends."
                    },
                    {
                        "label": "Form Transparency",
                        "details": "Segment long forms using steppers, showing progress and privacy messaging."
                    },
                    {
                        "label": "Performance",
                        "details": "Prefetch calculator logic and defer secondary scripts for fast interactions."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Scenario Comparison",
                        "description": "Save multiple scenarios with tabbed navigation and export to PDF."
                    },
                    {
                        "label": "Advisor Match",
                        "description": "Preference form surfaces curated advisor cards with trust badges."
                    },
                    {
                        "label": "Lead Capture Modal",
                        "description": "Contextual modal triggered when saving results, featuring consent controls."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Calculator Journey",
                        "steps": [
                            "Enter property and finance assumptions",
                            "Adjust sliders to evaluate payments",
                            "Save plan and opt into advisor outreach"
                        ]
                    },
                    {
                        "name": "Advisor Conversion",
                        "steps": [
                            "Complete qualification questions",
                            "Review recommended advisors with bios",
                            "Schedule consultation via embedded calendar"
                        ]
                    }
                ]
            },
            {
                "title": "Event Registration Hub",
                "summary": "Agenda previews, speaker bios, and ticketing flows optimized for webinar or summit registrations.",
                "targetUsers": "Event marketers maximizing attendance and engagement.",
                "uiConsiderations": [
                    {
                        "label": "Agenda Visualization",
                        "details": "Timeline collapses into accordion on mobile while staying keyboard navigable."
                    },
                    {
                        "label": "Accessible Media",
                        "details": "Speaker images with alt text, teaser videos with captions, and transcript links."
                    },
                    {
                        "label": "Fast Checkout",
                        "details": "Prefetch ticketing routes, provide wallet pay, and maintain focus order."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Ticket Selector",
                        "description": "Pricing table with currency toggle and perk tooltips."
                    },
                    {
                        "label": "Calendar Add-ons",
                        "description": "Add-to-calendar buttons for major providers with accessible messaging."
                    },
                    {
                        "label": "Reminder Preferences",
                        "description": "Attendee chooses email or SMS reminders and cadence."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Registration",
                        "steps": [
                            "Select ticket tier",
                            "Complete accessible form and payment",
                            "Receive confirmation with event hub link"
                        ]
                    },
                    {
                        "name": "Engagement",
                        "steps": [
                            "Log into attendee hub",
                            "Participate in live polls and Q&A",
                            "Download resources and network in chat"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Marketplaces",
        "valueProposition": "Two-sided marketplaces build trust, discovery, and transaction flows between buyers and sellers.",
        "monetizationNotes": [
            "Commissions, subscriptions, and promoted placements form the revenue core.",
            "Value-added logistics, insurance, or analytics create incremental upsides."
        ],
        "examples": [
            {
                "title": "Local Services Exchange",
                "summary": "Booking site connecting residents with vetted professionals and managing schedules.",
                "targetUsers": "Consumers booking providers and freelancers marketing services.",
                "uiConsiderations": [
                    {
                        "label": "Responsive Listing Grid",
                        "details": "Cards reflow into stacked list with sticky filters on mobile."
                    },
                    {
                        "label": "Trust Signals",
                        "details": "Verification badges, response time chips, and transparent pricing displays confidence."
                    },
                    {
                        "label": "Accessible Maps",
                        "details": "List alternatives, keyboard navigable markers, and textual location summaries."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Filter Drawer",
                        "description": "Multi-select filters with chips, price sliders, and saved searches."
                    },
                    {
                        "label": "Booking Flow",
                        "description": "Availability calendar with timezone awareness and secure payments."
                    },
                    {
                        "label": "Review Submission",
                        "description": "Guided review form with rating breakdowns, photos, and moderation queue."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Service Booking",
                        "steps": [
                            "Search by service and location",
                            "Compare provider profiles and read reviews",
                            "Book appointment with payment authorization"
                        ]
                    },
                    {
                        "name": "Provider Onboarding",
                        "steps": [
                            "Create profile and upload credentials",
                            "Set service catalog and availability",
                            "Publish listing and receive inquiries"
                        ]
                    }
                ]
            },
            {
                "title": "Digital Collectible Market",
                "summary": "Curated drops, auctions, and provenance tracking for limited digital assets.",
                "targetUsers": "Collectors discovering rare items and creators monetizing editions.",
                "uiConsiderations": [
                    {
                        "label": "Immersive Gallery",
                        "details": "Hero showcases drop with reduced-motion fallback and accessible media controls."
                    },
                    {
                        "label": "Performance",
                        "details": "Stream media progressively, cache bid data, and optimize for Core Web Vitals."
                    },
                    {
                        "label": "Accessible Auctions",
                        "details": "Live bid updates within polite regions and clear error handling for transactions."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Auction Participation",
                        "description": "Bid ladder with quick increments, confirmation modals, and receipts."
                    },
                    {
                        "label": "Watchlist",
                        "description": "Save interactions with toast confirmations and undo action."
                    },
                    {
                        "label": "Creator Profiles",
                        "description": "Timeline of releases, follow controls, and social sharing."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Drop Engagement",
                        "steps": [
                            "Preview drop details and rarity",
                            "Authenticate and verify payment source",
                            "Place bid or purchase instantly"
                        ]
                    },
                    {
                        "name": "Creator Listing",
                        "steps": [
                            "Upload asset and metadata",
                            "Define pricing model and schedule",
                            "Publish drop and monitor performance"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Affiliate Marketing",
        "valueProposition": "Affiliate properties translate influence into revenue with transparent tracking and optimized UX.",
        "monetizationNotes": [
            "Commissions, sponsorships, and data-driven placements drive earnings.",
            "Retention relies on evergreen SEO, newsletters, and niche authority."
        ],
        "examples": [
            {
                "title": "Product Comparison Review Site",
                "summary": "Editorial comparisons with affiliate CTAs, decision guides, and buyer tools.",
                "targetUsers": "High-intent shoppers researching purchases and publishers monetizing expertise.",
                "uiConsiderations": [
                    {
                        "label": "Comparison Layout",
                        "details": "Responsive tables collapse into stacked cards with sticky headers."
                    },
                    {
                        "label": "Disclosure Clarity",
                        "details": "Persistent affiliate disclosures and descriptive link text build trust."
                    },
                    {
                        "label": "SEO Performance",
                        "details": "Static generation, structured data, and optimized media for ranking."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Filter Controls",
                        "description": "Interactive filters update highlights instantly with accessible toggles."
                    },
                    {
                        "label": "Price Alerts",
                        "description": "Modal capturing email preferences with consent management."
                    },
                    {
                        "label": "Quick Compare",
                        "description": "Side-by-side drawer surfaces key differences with keyboard support."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Buyer Journey",
                        "steps": [
                            "Select category via navigation",
                            "Filter shortlist and read detailed review",
                            "Click affiliate link with disclosure banner"
                        ]
                    },
                    {
                        "name": "Content Refresh",
                        "steps": [
                            "Update specs in CMS",
                            "Preview layout across breakpoints",
                            "Publish with automated link validation"
                        ]
                    }
                ]
            },
            {
                "title": "Coupon & Cashback Portal",
                "summary": "Deal discovery with personalized feeds, copy-to-clipboard codes, and cashback tracking.",
                "targetUsers": "Deal seekers and affiliate managers optimizing promotions.",
                "uiConsiderations": [
                    {
                        "label": "Card-based Feed",
                        "details": "Offers display savings and expiry badges while stacking neatly on mobile."
                    },
                    {
                        "label": "Accessibility",
                        "details": "Focus styles, screen reader-friendly announcements, and timer descriptions."
                    },
                    {
                        "label": "Performance",
                        "details": "Prefetch merchant links, cache API responses, and support offline saved deals."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Personalized Feed",
                        "description": "Preferences tailor offers with ability to mute categories."
                    },
                    {
                        "label": "Copy Code",
                        "description": "Copy interaction triggers toast confirmation and auto-launches retailer site."
                    },
                    {
                        "label": "Earnings Dashboard",
                        "description": "Track cashback progress with CSV exports and mobile-friendly charts."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Coupon Redemption",
                        "steps": [
                            "Search or browse for retailer",
                            "Reveal code via accessible modal",
                            "Copy code and continue to merchant"
                        ]
                    },
                    {
                        "name": "Affiliate Reporting",
                        "steps": [
                            "Merchant logs into analytics portal",
                            "Filter performance by campaign",
                            "Download report or schedule email digest"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Subscription Services",
        "valueProposition": "Recurring digital memberships deliver sustained value through exclusive content, community, and ongoing service.",
        "monetizationNotes": [
            "Monthly or annual billing with tiered perks drives predictable revenue.",
            "Reduce churn via onboarding, success paths, and self-service plan controls."
        ],
        "examples": [
            {
                "title": "Premium Media Membership",
                "summary": "Exclusive articles, podcast series, and community events behind a metered paywall.",
                "targetUsers": "Niche publishers monetizing loyal audiences.",
                "uiConsiderations": [
                    {
                        "label": "Paywall Messaging",
                        "details": "Accessible modals describing benefits with alternative login path."
                    },
                    {
                        "label": "Responsive Media",
                        "details": "Adaptive players, transcripts, and offline download options."
                    },
                    {
                        "label": "Account Controls",
                        "details": "Manage subscription page with clear focus order and ARIA status messaging."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Tier Selection",
                        "description": "Pricing table with monthly/annual toggle and highlighted recommended plan."
                    },
                    {
                        "label": "Member Dashboard",
                        "description": "Personalized feed, progress tracking, and saved content collections."
                    },
                    {
                        "label": "Community Threads",
                        "description": "Discussion boards with moderation tools and inclusive language guidance."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Subscription Signup",
                        "steps": [
                            "Encounter paywall and review benefits",
                            "Select plan and complete secure checkout",
                            "Finish onboarding checklist introducing key perks"
                        ]
                    },
                    {
                        "name": "Retention Loop",
                        "steps": [
                            "Receive personalized weekly digest",
                            "Join live event or community challenge",
                            "Renew membership or upgrade tier"
                        ]
                    }
                ]
            },
            {
                "title": "Wellness Coaching Platform",
                "summary": "Guided programs with live classes, habit tracking, and nutrition plans for subscribers.",
                "targetUsers": "Health coaches scaling programs and wellness seekers building routines.",
                "uiConsiderations": [
                    {
                        "label": "Adaptive Layout",
                        "details": "Dashboard cards resize using CSS clamp with sticky habit tracker on mobile."
                    },
                    {
                        "label": "Inclusive Design",
                        "details": "High contrast palette, colorblind-safe charts, and reduced-motion toggles."
                    },
                    {
                        "label": "Responsive Scheduling",
                        "details": "Calendar with timezone detection, waitlist support, and ICS export."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Program Onboarding",
                        "description": "Questionnaire creates personalized plan with preview of weekly cadence."
                    },
                    {
                        "label": "Live Class RSVP",
                        "description": "Reserve spot, receive notifications, and join via accessible video interface."
                    },
                    {
                        "label": "Habit Tracker",
                        "description": "Animated streak indicators with textual alternatives and motivational nudges."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Daily Routine",
                        "steps": [
                            "Open dashboard and review action list",
                            "Complete guided session or log habit",
                            "Reflect on progress and adjust goals"
                        ]
                    },
                    {
                        "name": "Plan Adjustment",
                        "steps": [
                            "Modify program intensity",
                            "Preview impact on schedule",
                            "Confirm changes and notify accountability partner"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Advertising-Based Models",
        "valueProposition": "Ad-supported experiences maximize attention with engaging content, personalization, and brand-safe placements.",
        "monetizationNotes": [
            "Mix of programmatic display, video, native ads, and sponsorships.",
            "Data-informed targeting, frequency management, and branded content lift yield."
        ],
        "examples": [
            {
                "title": "Streaming News Experience",
                "summary": "Live and on-demand news with personalized feeds, accessible video, and advertiser dashboards.",
                "targetUsers": "Media orgs balancing journalism and monetization.",
                "uiConsiderations": [
                    {
                        "label": "Responsive Layout",
                        "details": "Modular grid reorders for tablet and mobile while keeping headlines prominent."
                    },
                    {
                        "label": "Accessible Players",
                        "details": "Closed captions, transcript support, and keyboard shortcuts for playback."
                    },
                    {
                        "label": "Viewable Ads",
                        "details": "Lazy-load units, reserve space to prevent CLS, and label sponsorships clearly."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Personalized Feed",
                        "description": "Topic preferences reorder stories and fetch related content."
                    },
                    {
                        "label": "Breaking Alerts",
                        "description": "Ticker updates through polite live regions with dismiss controls."
                    },
                    {
                        "label": "Advertiser Portal",
                        "description": "Brand uploads creative, selects audiences, and monitors viewability metrics."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Viewer Journey",
                        "steps": [
                            "Choose topics during onboarding",
                            "Watch live clip with mid-roll ad",
                            "Read related articles and share"
                        ]
                    },
                    {
                        "name": "Campaign Management",
                        "steps": [
                            "Upload creative and set targeting",
                            "Monitor performance dashboard",
                            "Adjust budget or pause flight"
                        ]
                    }
                ]
            },
            {
                "title": "Casual Gaming Arcade",
                "summary": "Browser mini-games with rewarded ads, leaderboards, and social play mechanics.",
                "targetUsers": "Publishers monetizing lightweight entertainment and advertisers seeking engagement.",
                "uiConsiderations": [
                    {
                        "label": "Performance",
                        "details": "Optimize canvas rendering, provide low-bandwidth mode, and prefetch assets."
                    },
                    {
                        "label": "Accessibility",
                        "details": "Alternative controls, colorblind-safe palettes, and captions for audio cues."
                    },
                    {
                        "label": "Ad Experience",
                        "details": "Rewarded ads with countdowns, skip options, and respect for motion settings."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Game Launch",
                        "description": "Preload assets with progress indicator and resume saved progress."
                    },
                    {
                        "label": "Rewarded Video",
                        "description": "Players opt into ads for boosts with clear reward summary."
                    },
                    {
                        "label": "Social Leaderboard",
                        "description": "Shareable leaderboards with moderation and privacy controls."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Gameplay Loop",
                        "steps": [
                            "Browse catalog and pick game",
                            "Play session with interstitial ad",
                            "Claim reward and challenge friends"
                        ]
                    },
                    {
                        "name": "Advertiser Setup",
                        "steps": [
                            "Configure campaign targeting",
                            "Preview placements and pacing",
                            "Review performance analytics"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Freemium Models",
        "valueProposition": "Freemium apps offer compelling core value while showcasing premium features inside the browser.",
        "monetizationNotes": [
            "Free tier drives adoption; paywalls leverage collaboration, storage, or advanced analytics.",
            "Lifecycle nudges, contextual upsells, and usage dashboards convert power users."
        ],
        "examples": [
            {
                "title": "Productivity Notes App",
                "summary": "Realtime note taking with collaborative editing, offline sync, and premium organization tools.",
                "targetUsers": "Students, teams, and knowledge workers capturing structured information.",
                "uiConsiderations": [
                    {
                        "label": "Editor Accessibility",
                        "details": "Semantic headings, shortcut hints, and ARIA-labelled formatting controls."
                    },
                    {
                        "label": "Responsive Workspace",
                        "details": "Split view collapses into swipeable panes on phones without losing context."
                    },
                    {
                        "label": "Upgrade Nudges",
                        "details": "Usage meters and inline prompts appear near gated features with dismiss options."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Collaborative Editing",
                        "description": "Presence avatars, comment threads, and version history with diff views."
                    },
                    {
                        "label": "Template Gallery",
                        "description": "Searchable templates with preview and quick add."
                    },
                    {
                        "label": "Offline Sync",
                        "description": "Sync status badges, conflict resolution modals, and manual refresh controls."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Note Creation",
                        "steps": [
                            "Create note from template",
                            "Insert media and structured blocks",
                            "Share and assign permissions"
                        ]
                    },
                    {
                        "name": "Upgrade Path",
                        "steps": [
                            "Reach storage or collaborator limit",
                            "Review plan comparison",
                            "Complete checkout inside billing modal"
                        ]
                    }
                ]
            },
            {
                "title": "Design Collaboration Workspace",
                "summary": "Browser-based design review with commenting, asset export, and developer handoff.",
                "targetUsers": "Designers, stakeholders, and engineers collaborating on product UI.",
                "uiConsiderations": [
                    {
                        "label": "Scalable Canvas",
                        "details": "Smooth pan/zoom with keyboard parity and focus safe zones."
                    },
                    {
                        "label": "Accessibility",
                        "details": "Screen reader-friendly comment threads and color contrast checks."
                    },
                    {
                        "label": "Performance",
                        "details": "Chunked rendering, worker-powered diffing, and board prefetching."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Annotation Threads",
                        "description": "Pin feedback with resolve states, mentions, and notifications."
                    },
                    {
                        "label": "Version Timeline",
                        "description": "Snapshot history with comparisons and rollback."
                    },
                    {
                        "label": "Developer Handoff",
                        "description": "Inspect mode reveals tokens, measurements, and code snippets."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Design Review",
                        "steps": [
                            "Open shared board",
                            "Leave annotated comments",
                            "Approve or request changes"
                        ]
                    },
                    {
                        "name": "Plan Upgrade",
                        "steps": [
                            "Hit project or asset limit",
                            "Open billing panel with usage insights",
                            "Upgrade to unlock advanced export features"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Crowdfunding Platforms",
        "valueProposition": "Crowdfunding brings communities together through transparent progress, storytelling, and secure payments.",
        "monetizationNotes": [
            "Platform fees, payment processing, and promotional tools drive revenue.",
            "Post-campaign analytics, fulfillment, and community features encourage retention."
        ],
        "examples": [
            {
                "title": "Creative Project Crowdfunding",
                "summary": "Campaign narratives with tiered rewards, stretch goals, and backer updates.",
                "targetUsers": "Artists and makers funding new releases with community support.",
                "uiConsiderations": [
                    {
                        "label": "Structured Storytelling",
                        "details": "Modular sections for story, budget, and timeline collapse gracefully on mobile."
                    },
                    {
                        "label": "Accessibility",
                        "details": "Captioned media, semantic progress bars, and descriptive reward selectors."
                    },
                    {
                        "label": "Trust Signals",
                        "details": "Creator verification, fulfillment history, and risk disclosures visible."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Reward Pledge",
                        "description": "Selectable tiers with quantity badges and shipping handling."
                    },
                    {
                        "label": "Campaign Updates",
                        "description": "Creator posts with notifications and comment threads."
                    },
                    {
                        "label": "Share Toolkit",
                        "description": "Social graphics, referral codes, and embeddable widgets."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Backer Pledge",
                        "steps": [
                            "Review campaign overview",
                            "Select reward tier and confirm payment",
                            "Receive confirmation and delivery timeline"
                        ]
                    },
                    {
                        "name": "Creator Update",
                        "steps": [
                            "Draft update with editor",
                            "Preview and schedule notification",
                            "Publish and track engagement"
                        ]
                    }
                ]
            },
            {
                "title": "Equity Crowdfunding Platform",
                "summary": "Compliant fundraising for startups with investor onboarding and reporting dashboards.",
                "targetUsers": "Founders raising capital and investors diversifying portfolios.",
                "uiConsiderations": [
                    {
                        "label": "Compliance Workflows",
                        "details": "KYC and accreditation forms with stepper, save state, and status messaging."
                    },
                    {
                        "label": "Data Rooms",
                        "details": "Tabbed interface for documents, financials, and FAQs optimized for tablets."
                    },
                    {
                        "label": "Accessible Charts",
                        "details": "Provide textual summaries and descriptive tooltips for performance data."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Investment Flow",
                        "description": "Input amount, review share allocation, and sign agreements digitally."
                    },
                    {
                        "label": "Due Diligence",
                        "description": "Collaborative Q&A with notifications and document versioning."
                    },
                    {
                        "label": "Milestone Reporting",
                        "description": "Post-raise updates with KPI dashboards and payout schedules."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Investor Onboarding",
                        "steps": [
                            "Complete identity verification",
                            "Browse deals by industry",
                            "Follow campaigns and set alerts"
                        ]
                    },
                    {
                        "name": "Campaign Launch",
                        "steps": [
                            "Submit listing with disclosures",
                            "Pass compliance review",
                            "Go live with promotional assets"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Online Education",
        "valueProposition": "Web-first learning products deliver interactive lessons, communities, and assessments anywhere.",
        "monetizationNotes": [
            "Course sales, certifications, subscriptions, and B2B licensing diversify revenue.",
            "Retention grows through progress tracking, accountability, and cohort community."
        ],
        "examples": [
            {
                "title": "Cohort Learning Platform",
                "summary": "Time-boxed cohorts with live sessions, assignments, and peer collaboration.",
                "targetUsers": "Educators delivering immersive bootcamps or workshops.",
                "uiConsiderations": [
                    {
                        "label": "Schedule Visibility",
                        "details": "Calendar with timezone detection, reminders, and sync to calendar."
                    },
                    {
                        "label": "Accessibility",
                        "details": "Captioned streams, keyboard operable breakout rooms, and contrast-friendly status chips."
                    },
                    {
                        "label": "Engagement Feedback",
                        "details": "Progress bars, streaks, and completion confetti honoring reduced motion preferences."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Assignment Submission",
                        "description": "Upload files, record audio, or embed links with rubric preview."
                    },
                    {
                        "label": "Live Session Hub",
                        "description": "Join video, chat, polls, and resources in a responsive layout."
                    },
                    {
                        "label": "Community Forum",
                        "description": "Threaded discussions with moderation, reactions, and search."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Learner Onboarding",
                        "steps": [
                            "Complete profile and goals",
                            "Review syllabus and expectations",
                            "Join community space and sync calendar"
                        ]
                    },
                    {
                        "name": "Module Completion",
                        "steps": [
                            "Consume lessons and live session",
                            "Submit assignment for feedback",
                            "Review instructor comments and unlock next module"
                        ]
                    }
                ]
            },
            {
                "title": "Microlearning Library",
                "summary": "Short lessons with adaptive quizzes, streak mechanics, and certification paths.",
                "targetUsers": "Corporate L&D teams and lifelong learners.",
                "uiConsiderations": [
                    {
                        "label": "Responsive Lesson Cards",
                        "details": "Cards communicate duration and difficulty while stacking cleanly on mobile."
                    },
                    {
                        "label": "Quiz Accessibility",
                        "details": "Keyboard navigable options, descriptive feedback, and alternate question formats."
                    },
                    {
                        "label": "Offline Support",
                        "details": "Allow download for later, sync progress when back online, and show status badges."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Adaptive Quiz Engine",
                        "description": "Adjusts difficulty, explains answers, and suggests follow-up content."
                    },
                    {
                        "label": "Progress Dashboard",
                        "description": "Visualizes streaks, XP, and certificate readiness with accessible charts."
                    },
                    {
                        "label": "Recommendation Feed",
                        "description": "Personalized lesson suggestions based on goals and history."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Lesson Flow",
                        "steps": [
                            "Select lesson from recommended list",
                            "Complete content and quiz",
                            "Earn badge and queue next lesson"
                        ]
                    },
                    {
                        "name": "Certificate Path",
                        "steps": [
                            "Enroll in curated track",
                            "Finish required modules",
                            "Share certificate with employer"
                        ]
                    }
                ]
            }
        ]
    },
    {
        "category": "Service-Based Businesses",
        "valueProposition": "Service brands use the browser to attract clients, deliver engagements, and maintain retention.",
        "monetizationNotes": [
            "Revenue from projects, retainers, and maintenance packages.",
            "Upsell via add-on services, referral programs, and knowledge products."
        ],
        "examples": [
            {
                "title": "Consulting Agency Portal",
                "summary": "Showcases expertise, manages proposals, and hosts client workspaces.",
                "targetUsers": "Consultancies converting leads and collaborating with clients.",
                "uiConsiderations": [
                    {
                        "label": "Credibility Layout",
                        "details": "Hero with proof points, anchored navigation, and accessible testimonial sliders."
                    },
                    {
                        "label": "Detailed Forms",
                        "details": "Discovery forms with grouped questions, progress summary, and auto-save."
                    },
                    {
                        "label": "Client Dashboards",
                        "details": "Role-based dashboards with task lists and shared documents."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Proposal Builder",
                        "description": "Guided questionnaire generating branded proposal PDF."
                    },
                    {
                        "label": "Client Workspace",
                        "description": "Secure portal for milestones, files, and approvals."
                    },
                    {
                        "label": "Scheduling Flow",
                        "description": "Embedded calendar with timezone sync and intake questionnaire."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Lead Intake",
                        "steps": [
                            "Review service packages",
                            "Submit detailed inquiry",
                            "Receive confirmation with scheduling link"
                        ]
                    },
                    {
                        "name": "Client Onboarding",
                        "steps": [
                            "Share kickoff checklist in portal",
                            "Upload necessary documents",
                            "Start project with milestone plan"
                        ]
                    }
                ]
            },
            {
                "title": "Telehealth Practice",
                "summary": "HIPAA-aware telehealth with booking, virtual visits, and care plan follow-up.",
                "targetUsers": "Clinicians delivering remote care and patients seeking convenient appointments.",
                "uiConsiderations": [
                    {
                        "label": "Compliance Messaging",
                        "details": "Clear consent language, secure indicators, and privacy notices."
                    },
                    {
                        "label": "Video Visit UX",
                        "details": "Device checks, low-bandwidth mode, and accessible controls."
                    },
                    {
                        "label": "Patient Dashboard",
                        "details": "Timeline of visits, prescriptions, and tasks optimized for mobile."
                    }
                ],
                "keyInteractions": [
                    {
                        "label": "Appointment Scheduling",
                        "description": "Insurance verification, intake forms, and automated reminders."
                    },
                    {
                        "label": "Virtual Consultation",
                        "description": "Secure video with shared notes, file upload, and e-prescription."
                    },
                    {
                        "label": "Care Plan Management",
                        "description": "Interactive plan with check-ins, reminders, and outcome tracking."
                    }
                ],
                "primaryFlows": [
                    {
                        "name": "Patient Intake",
                        "steps": [
                            "Create account and consent to policies",
                            "Select provider and time",
                            "Complete intake questionnaire"
                        ]
                    },
                    {
                        "name": "Visit Follow-up",
                        "steps": [
                            "Provider logs visit summary",
                            "Patient reviews care plan",
                            "System schedules follow-up reminders"
                        ]
                    }
                ]
            }
        ]
    }
]


def main() -> None:
    output_path = Path(__file__).resolve().parents[1] / "data" / "businessModels.ts"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    types_block = """export type Interaction = {\n  label: string;\n  description: string;\n};\n\nexport type UIConsideration = {\n  label: string;\n  details: string;\n};\n\nexport type UserFlow = {\n  name: string;\n  steps: string[];\n};\n\nexport type BusinessExample = {\n  title: string;\n  summary: string;\n  targetUsers: string;\n  uiConsiderations: UIConsideration[];\n  keyInteractions: Interaction[];\n  primaryFlows: UserFlow[];\n};\n\nexport type BusinessModel = {\n  category: string;\n  valueProposition: string;\n  monetizationNotes: string[];\n  examples: BusinessExample[];\n};\n\n"""

    data_block = json.dumps(BUSINESS_MODELS, indent=2, ensure_ascii=False)

    with output_path.open("w", encoding="utf-8") as file:
        file.write(types_block)
        file.write("export const businessModels: BusinessModel[] = ")
        file.write(data_block)
        file.write(";\n")


if __name__ == "__main__":
    main()
