import codecs
import re

path = 'c:/Users/priya/Downloads/SannidhiSriram-06.github.io-main/SannidhiSriram-06.github.io-main/index.html'
with codecs.open(path, 'r', 'utf-8') as f:
    text = f.read()

# Replacements
text = text.replace('Sannidhi Sriram — Cloud & DevOps Engineer', 'Priyanshu Sharma — Cybersecurity Researcher & Software Developer')
text = text.replace('Portfolio of Sannidhi Durga Pavan Sriram — Cloud and DevOps-focused Software Engineer specializing in AWS, Azure, CI/CD, and Infrastructure as Code.', 'Portfolio of Priyanshu Sharma — Cybersecurity Researcher and Software Developer.')
text = text.replace('Sannidhi Sriram, Cloud Engineer, DevOps, AWS, Azure, Portfolio', 'Priyanshu Sharma, Cybersecurity, Software Developer, Portfolio')
text = text.replace('Sannidhi Durga Pavan Sriram', 'Priyanshu Sharma')
text = text.replace('https://sannidhisriram-06.github.io/portfolio/', 'https://Priyanshu10s.github.io/portfolio/')
text = text.replace('og-preview.png', '')

text = text.replace('<a href="#hero" class="navbar-logo">SS</a>', '<a href="#hero" class="navbar-logo">PS</a>')
text = text.replace('Sriram_Devops_FEB23rd.pdf', '#')

text = text.replace('<p class="hero-title animate-in delay-2">Cloud & DevOps Engineer</p>', '<p class="hero-title animate-in delay-2">Cybersecurity Researcher &amp; Software Developer</p>')
text = text.replace('''Building scalable, highly available and resilient cloud
                infrastructure and automated deployment
                pipelines on AWS & Azure.''', 'Passionate about building secure systems and optimized software solutions.')

# About Text
about_old = '''<div class="about-text reveal-left">
                    <p>Cloud and DevOps-focused Computer Science student with hands-on experience deploying, monitoring,
                        and supporting applications on <strong>AWS</strong> and <strong>Azure</strong>.</p>
                    <p>Proficient in CI/CD pipeline execution, cloud infrastructure provisioning, service health
                        monitoring, and incident troubleshooting. Experienced with <strong>CloudWatch</strong> and
                        <strong>Azure Monitor</strong> for observability, <strong>GitHub Actions</strong> for automated
                        deployment workflows, and <strong>Terraform</strong> for infrastructure provisioning.
                    </p>
                    <p>Familiar with IAM access management, RBAC, and DevSecOps practices including security scanning
                        and secret management.</p>
                </div>'''

about_new = '''<div class="about-text reveal-left">
                    <p>Cybersecurity Researcher and Software Developer with hands-on experience architecting web applications, tracking real-time systems, and analyzing security events.</p>
                    <p>Proficient in data handling logic, Python aggregation tools, and implementing lightweight SIEM systems. Experienced with <strong>Wireshark</strong>, <strong>Nmap</strong>, and <strong>Burp Suite</strong> for security, and <strong>AWS</strong> for cloud infrastructure.</p>
                    <p>Passionate about boosting discovery speed, reducing latency, and delivering secure, cross-platform solutions.</p>
                </div>'''
text = text.replace(about_old, about_new)

old_highlights = '''<div class="about-highlights reveal-right">
                    <div class="highlight-card">
                        <span class="highlight-number">6</span>
                        <span class="highlight-label">Cloud Certifications</span>
                    </div>
                    <div class="highlight-card">
                        <span class="highlight-number">2</span>
                        <span class="highlight-label">Cloud Platforms</span>
                    </div>
                    <div class="highlight-card">
                        <span class="highlight-number">3</span>
                        <span class="highlight-label">Cloud Native Projects</span>
                    </div>
                </div>'''
new_highlights = '''<div class="about-highlights reveal-right">
                    <div class="highlight-card">
                        <span class="highlight-number">3</span>
                        <span class="highlight-label">Top Certifications</span>
                    </div>
                    <div class="highlight-card">
                        <span class="highlight-number">6+</span>
                        <span class="highlight-label">Security Tools</span>
                    </div>
                    <div class="highlight-card">
                        <span class="highlight-number">3</span>
                        <span class="highlight-label">Major Projects</span>
                    </div>
                </div>'''
text = text.replace(old_highlights, new_highlights)

edu_old = '''<h3 class="edu-degree">B.Tech, Computer Science & Engineering</h3>
                        <p class="edu-school">Lovely Professional University — Phagwara, Punjab</p>
                    </div>
                    <div class="edu-meta">
                        <span class="edu-date">Aug 2023 – May 2027</span>
                        <span class="edu-gpa">CGPA: 7.14 / 10</span>
                    </div>
                </div>
                <div class="edu-details">
                    <p class="edu-minor"><strong>Minor:</strong> Cloud Computing</p>
                    <div class="edu-coursework">
                        <h4>Relevant Coursework</h4>
                        <div class="coursework-list">
                            <span class="coursework-item">Cloud Microservices <em>(O Grade)</em></span>
                            <span class="coursework-item">Cloud Architecture & Implementation II <em>(A+
                                    Grade)</em></span>
                            <span class="coursework-item">Managing Cloud Solutions <em>(A Grade)</em></span>
                        </div>
                    </div>'''
edu_new = '''<h3 class="edu-degree">Bachelor of Technology in Computer Science and Engineering</h3>
                        <p class="edu-school">Lovely Professional University — Phagwara, Punjab</p>
                    </div>
                    <div class="edu-meta">
                        <span class="edu-date">Aug 2023 – July 2027</span>
                        <span class="edu-gpa">CGPA: 6.38</span>
                    </div>
                </div>
                <div class="edu-details">
                    <p class="edu-minor"><strong>Prior Schooling:</strong> Jai Public School, Kota</p>
                    <div class="edu-coursework">
                        <h4>Scores</h4>
                        <div class="coursework-list">
                            <span class="coursework-item">Intermediate <em>(78.20%)</em></span>
                            <span class="coursework-item">Matriculation <em>(62.80%)</em></span>
                        </div>
                    </div>'''
text = text.replace(edu_old, edu_new)

# Skills Grid
skills_grid_pattern = re.compile(r'<div class="skills-grid">.*?</div>\n            <div class="currently-learning reveal">', re.DOTALL)
new_skills = '''<div class="skills-grid">
                <div class="skill-category reveal">
                    <h3 class="skill-category-title">Languages</h3>
                    <div class="skill-chips">
                        <span class="chip">C++</span>
                        <span class="chip">Python</span>
                        <span class="chip">HTML</span>
                        <span class="chip">CSS</span>
                        <span class="chip">JavaScript</span>
                        <span class="chip">Java</span>
                    </div>
                </div>
                <div class="skill-category reveal">
                    <h3 class="skill-category-title">Security Stack</h3>
                    <div class="skill-chips">
                        <span class="chip">Wireshark</span>
                        <span class="chip">Nmap</span>
                        <span class="chip">Nessus</span>
                        <span class="chip">Burp Suite</span>
                        <span class="chip">Hydra</span>
                        <span class="chip">SIEM</span>
                    </div>
                </div>
                <div class="skill-category reveal">
                    <h3 class="skill-category-title">Cloud & OS</h3>
                    <div class="skill-chips">
                        <span class="chip">Linux</span>
                        <span class="chip">Ubuntu</span>
                        <span class="chip">Parrot OS</span>
                        <span class="chip">AWS</span>
                    </div>
                </div>
            </div>
            <div class="currently-learning reveal">'''
text = skills_grid_pattern.sub(new_skills, text)

old_learning = '''<div class="learning-chips">
                    <span class="chip chip-learning">Kubernetes</span>
                    <span class="chip chip-learning">Harness CD</span>
                    <span class="chip chip-learning">Prometheus</span>
                    <span class="chip chip-learning">Grafana</span>
                    <span class="chip chip-learning">ArgoCD</span>
                </div>'''
new_learning = '''<div class="learning-chips">
                    <span class="chip chip-learning">Advanced Penetration Testing</span>
                    <span class="chip chip-learning">Threat Hunting</span>
                    <span class="chip chip-learning">Cloud Security</span>
                </div>'''
text = text.replace(old_learning, new_learning)

exp_old = '''<h3 class="timeline-role">AI Intern — Cloud Deployment Lead</h3>
                                <p class="timeline-company">Infosys Springboard Virtual Internship</p>
                            </div>
                            <div class="timeline-meta">
                                <span class="timeline-date">Feb 2026 – Mar 2026</span>
                                <span class="timeline-location">Remote, India</span>
                            </div>
                        </div>
                        <ul class="timeline-details">
                            <li>Designed and documented proposed AWS architecture (CloudFront, S3, API Gateway, ECS
                                Fargate, Cognito, RDS) for scalable OCR inference workflows; defined service
                                interactions, authentication flow, and data routing for planned deployment.</li>
                            <li>Created cloud architecture diagrams covering compute, storage, authentication, and API
                                layers, ensuring alignment with security, scalability, and HA requirements; documented
                                deployment strategy and operational workflows for ML inference services.</li>
                            <li>Initialized and managed Git repository, onboarded 25-member cohort collaborators,
                                enforced version control workflows, and maintained deployment documentation for
                                consistent cloud deployment preparation.</li>
                        </ul>
                        <div class="timeline-tags">
                            <span class="tag">AWS</span>
                            <span class="tag">CloudFront</span>
                            <span class="tag">ECS Fargate</span>
                            <span class="tag">S3</span>
                            <span class="tag">Cognito</span>
                            <span class="tag">API Gateway</span>
                        </div>'''
exp_new = '''<h3 class="timeline-role">Product Price Comparison Lead (Internship)</h3>
                                <p class="timeline-company">Infosys</p>
                            </div>
                            <div class="timeline-meta">
                                <span class="timeline-date">Dec 2025 – Present</span>
                                <span class="timeline-location">Remote</span>
                            </div>
                        </div>
                        <ul class="timeline-details">
                            <li>Architected a web application for cross-platform price comparisons and optimized data handling logic.</li>
                            <li>Boosted price discovery speed by 25% and reduced decision-making time by 40% through efficient algorithm design.</li>
                        </ul>
                        <div class="timeline-tags">
                            <span class="tag">Python</span>
                            <span class="tag">Web Architecture</span>
                            <span class="tag">Data Handling</span>
                        </div>'''
text = text.replace(exp_old, exp_new)

proj_pattern = re.compile(r'<div class="carousel-track" id="carouselTrack">.*?</div>\n                </div>\n                <button class="carousel-arrow carousel-arrow-right"', re.DOTALL)
new_proj = '''<div class="carousel-track" id="carouselTrack">
                        <article class="project-card carousel-slide">
                            <div class="project-card-header">
                                <div class="project-icon">
                                    <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2" ry="2" /><line x1="8" y1="21" x2="16" y2="21" /><line x1="12" y1="17" x2="12" y2="21" /></svg>
                                </div>
                                <span class="project-date">Recent</span>
                            </div>
                            <h3 class="project-title">PriceCom</h3>
                            <p class="project-desc">Python-based web aggregation tool for cross-platform price comparisons.</p>
                            <ul class="project-bullets">
                                <li><strong>Highlight:</strong> Boosted price discovery speed by 25%.</li>
                                <li>Reduced decision-making time by 40%.</li>
                            </ul>
                            <div class="project-tags">
                                <span class="tag">Python</span>
                                <span class="tag">Web Aggregation</span>
                            </div>
                        </article>
                        
                        <article class="project-card carousel-slide">
                            <div class="project-card-header">
                                <div class="project-icon">
                                    <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2L2 7l10 5 10-5-10-5z" /><path d="M2 17l10 5 10-5" /><path d="M2 12l10 5 10-5" /></svg>
                                </div>
                                <span class="project-date">Recent</span>
                            </div>
                            <h3 class="project-title">BiTracer v1.3</h3>
                            <p class="project-desc">Real-time Bitcoin tracking system for automated data analysis.</p>
                            <ul class="project-bullets">
                                <li><strong>Highlight:</strong> Accelerated data analysis by 30%.</li>
                                <li>Reduced latency by 20% compared to previous solutions.</li>
                            </ul>
                            <div class="project-tags">
                                <span class="tag">Real-time Data</span>
                                <span class="tag">Crypto Tracking</span>
                            </div>
                        </article>

                        <article class="project-card carousel-slide">
                            <div class="project-card-header">
                                <div class="project-icon">
                                    <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20" /><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z" /></svg>
                                </div>
                                <span class="project-date">Recent</span>
                            </div>
                            <h3 class="project-title">FacSiem</h3>
                            <p class="project-desc">Lightweight Python-based SIEM system for fast incident response.</p>
                            <ul class="project-bullets">
                                <li><strong>Highlight:</strong> Processes 500+ security events per minute.</li>
                                <li>Achieved 25% faster incident response times.</li>
                            </ul>
                            <div class="project-tags">
                                <span class="tag">Python</span>
                                <span class="tag">SIEM</span>
                                <span class="tag">Security</span>
                            </div>
                        </article>
                    </div>
                </div>
                <button class="carousel-arrow carousel-arrow-right"'''
text = proj_pattern.sub(new_proj, text)

cert_pattern = re.compile(r'<div class="certs-grid">.*?</div>\n        </div>\n    </section>', re.DOTALL)
new_certs = '''<div class="certs-grid">
                <div class="cert-card cert-link reveal" style="padding: 24px; text-decoration: none; color: inherit; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px;">
                    <div class="cert-badge" style="display:inline-block; padding:4px 8px; border-radius:4px; font-size:12px; font-weight:bold; margin-bottom:12px; background:rgba(0,188,212,0.1); color:#00bcd4;">CISCO</div>
                    <div class="cert-info">
                        <h3 class="cert-name" style="font-size: 1.1rem; margin-bottom: 4px;">Networking Basics</h3>
                        <p class="cert-issuer" style="color: #999; font-size: 0.9rem;">CISCO</p>
                    </div>
                </div>
                <div class="cert-card cert-link reveal" style="padding: 24px; text-decoration: none; color: inherit; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px;">
                    <div class="cert-badge" style="display:inline-block; padding:4px 8px; border-radius:4px; font-size:12px; font-weight:bold; margin-bottom:12px; background:rgba(33,150,243,0.1); color:#2196f3;">Infosys</div>
                    <div class="cert-info">
                        <h3 class="cert-name" style="font-size: 1.1rem; margin-bottom: 4px;">CompTIA Network+</h3>
                        <p class="cert-issuer" style="color: #999; font-size: 0.9rem;">Infosys</p>
                    </div>
                </div>
                <div class="cert-card cert-link reveal" style="padding: 24px; text-decoration: none; color: inherit; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px;">
                    <div class="cert-badge oracle" style="display:inline-block; padding:4px 8px; border-radius:4px; font-size:12px; font-weight:bold; margin-bottom:12px; background:rgba(248,0,0,0.1); color:#f80000;">Oracle</div>
                    <div class="cert-info">
                        <h3 class="cert-name" style="font-size: 1.1rem; margin-bottom: 4px;">Oracle Certified Foundation Associate</h3>
                        <p class="cert-issuer" style="color: #999; font-size: 0.9rem;">Oracle</p>
                    </div>
                </div>
            </div>
        </div>
    </section>'''
text = cert_pattern.sub(new_certs, text)

text = text.replace('sannidhisriram8@gmail.com', 'priyanshusharna37@gmail.com')
text = text.replace('linkedin.com/in/sannidhi-sriram', 'linkedin.com/in/Priyanshu10s')
text = text.replace('https://linkedin.com/in/sannidhi-sriram', 'https://linkedin.com/in/Priyanshu10s')
text = text.replace('github.com/SannidhiSriram-06', 'github.com/Priyanshu10s')
text = text.replace('https://github.com/SannidhiSriram-06', 'https://github.com/Priyanshu10s')
text = text.replace('I\'m always open to discussing cloud architecture, DevOps best practices,\n                or new opportunities.', 'I\'m always open to discussing cybersecurity, software development, or new opportunities.')
text = text.replace('2026 Sannidhi Durga Pavan Sriram', '2026 Priyanshu Sharma')
text = text.replace('+91 6350023374', '')

with codecs.open(path, 'w', 'utf-8') as f:
    f.write(text)
print("Updated HTML written.")
