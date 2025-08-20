// Campus navigation management
class CampusNavigation {
    constructor() {
        this.currentSection = null;
        this.navigationData = null;
        this.isLoading = false;
    }

    async init() {
        try {
            this.isLoading = true;
            await this.loadNavigationStructure();
            this.setupEventListeners();
            this.highlightCurrentSection();
        } catch (error) {
            console.error('Failed to initialize campus navigation:', error);
            this.showNavigationError(error.message);
        } finally {
            this.isLoading = false;
        }
    }

    async loadNavigationStructure() {
        try {
            const response = await fetch('/api/campus-navigation');
            const data = await response.json();
            
            if (data.error) {
                // Handle "not configured" responses gracefully
                this.showNavigationNotConfigured(data.message);
                return;
            }
            
            this.navigationData = data;
            this.renderNavigation();
        } catch (error) {
            console.error('Navigation loading error:', error);
            this.showNavigationError(error.message);
        }
    }

    renderNavigation() {
        const navContainer = document.querySelector('.campus-nav');
        if (!navContainer) return;

        if (!this.navigationData || !this.navigationData.sections) {
            this.showNavigationError('Campus navigation data not available');
            return;
        }

        // Clear existing navigation
        navContainer.innerHTML = '';

        // Render navigation items from real data
        this.navigationData.sections.forEach(section => {
            const navItem = document.createElement('li');
            navItem.className = 'campus-nav-item';
            
            const navLink = document.createElement('a');
            navLink.className = 'campus-nav-link';
            navLink.href = section.url || '#';
            navLink.dataset.section = section.id;
            
            navLink.innerHTML = `
                <i class="campus-nav-icon fas fa-${section.icon || 'building'}"></i>
                ${section.name}
            `;
            
            navItem.appendChild(navLink);
            navContainer.appendChild(navItem);
        });
    }

    showNavigationNotConfigured(message) {
        const navContainer = document.querySelector('.campus-nav');
        if (!navContainer) return;

        navContainer.innerHTML = `
            <li class="campus-nav-item">
                <div class="matrix-alert matrix-alert-warning">
                    <i class="fas fa-exclamation-triangle"></i>
                    <strong>Configuration Required:</strong><br>
                    ${message}
                </div>
            </li>
        `;
    }

    showNavigationError(message) {
        const navContainer = document.querySelector('.campus-nav');
        if (!navContainer) return;

        navContainer.innerHTML = `
            <li class="campus-nav-item">
                <div class="matrix-alert matrix-alert-error">
                    <strong>Navigation Error:</strong><br>
                    ${message}
                </div>
            </li>
        `;
    }

    setupEventListeners() {
        // Navigation click handlers
        document.addEventListener('click', (e) => {
            if (e.target.closest('.campus-nav-link')) {
                e.preventDefault();
                const link = e.target.closest('.campus-nav-link');
                const section = link.dataset.section;
                this.navigateToSection(section);
            }
        });

        // Handle browser back/forward
        window.addEventListener('popstate', (e) => {
            if (e.state && e.state.section) {
                this.navigateToSection(e.state.section, false);
            }
        });
    }

    navigateToSection(sectionId, updateHistory = true) {
        if (this.isLoading) return;

        // Update active navigation state
        this.setActiveNavigation(sectionId);
        
        // Load section content
        this.loadSectionContent(sectionId);
        
        // Update browser history
        if (updateHistory) {
            const url = new URL(window.location);
            url.searchParams.set('section', sectionId);
            history.pushState({ section: sectionId }, '', url);
        }
        
        this.currentSection = sectionId;
    }

    setActiveNavigation(sectionId) {
        // Remove active class from all navigation links
        document.querySelectorAll('.campus-nav-link').forEach(link => {
            link.classList.remove('active');
        });
        
        // Add active class to current section
        const activeLink = document.querySelector(`[data-section="${sectionId}"]`);
        if (activeLink) {
            activeLink.classList.add('active');
        }
    }

    async loadSectionContent(sectionId) {
        const contentBody = document.querySelector('.content-body');
        if (!contentBody) return;

        // Show loading state
        const loadingElement = showMatrixLoading(contentBody);
        contentBody.innerHTML = '';
        contentBody.appendChild(loadingElement);

        try {
            // Attempt to load real content for the section
            const response = await fetch(`/api/section-content/${sectionId}`);
            const contentData = await response.json();
            
            if (contentData.error) {
                this.showContentNotConfigured(sectionId, contentData.message);
            } else {
                this.renderSectionContent(contentData);
            }
            
        } catch (error) {
            console.error(`Failed to load section ${sectionId}:`, error);
            this.showContentError(sectionId, error.message);
        } finally {
            hideMatrixLoading(loadingElement);
        }
    }

    renderSectionContent(contentData) {
        const contentBody = document.querySelector('.content-body');
        if (!contentBody) return;

        contentBody.innerHTML = `
            <div class="content-grid">
                ${contentData.widgets ? contentData.widgets.map(widget => `
                    <div class="content-widget">
                        <div class="widget-header">${widget.title}</div>
                        <div class="widget-content">
                            ${widget.content}
                            ${widget.link ? `<br><br><a href="${widget.link}" class="matrix-btn"><i class="fas fa-external-link-alt"></i> Open Module</a>` : ''}
                        </div>
                    </div>
                `).join('') : ''}
            </div>
        `;
    }

    showContentNotConfigured(sectionId, message) {
        const contentBody = document.querySelector('.content-body');
        if (!contentBody) return;

        contentBody.innerHTML = `
            <div class="layout-empty">
                <i class="fas fa-cog fa-3x mb-3"></i>
                <h3>Configuration Required</h3>
                <p>${message}</p>
                <p><strong>Section:</strong> ${sectionId}</p>
                <div class="matrix-alert matrix-alert-warning">
                    Configure external services to enable section content.
                </div>
            </div>
        `;
    }

    showContentError(sectionId, message) {
        const contentBody = document.querySelector('.content-body');
        if (!contentBody) return;

        contentBody.innerHTML = `
            <div class="layout-error">
                <h3>Section Unavailable</h3>
                <p>${message}</p>
                <p><strong>Section:</strong> ${sectionId}</p>
                <div class="matrix-alert matrix-alert-error">
                    Please ensure all required external services are configured and accessible.
                </div>
            </div>
        `;
    }

    highlightCurrentSection() {
        // Get section from URL params
        const urlParams = new URLSearchParams(window.location.search);
        const section = urlParams.get('section');
        
        if (section) {
            this.navigateToSection(section, false);
        } else if (this.navigationData && this.navigationData.sections && this.navigationData.sections.length > 0) {
            // Default to first section if no section specified
            this.navigateToSection(this.navigationData.sections[0].id, false);
        } else {
            // Show default content if no navigation data
            this.showDefaultContent();
        }
    }
    
    showDefaultContent() {
        const contentBody = document.querySelector('.content-body');
        if (!contentBody) return;

        contentBody.innerHTML = `
            <div class="layout-empty">
                <i class="fas fa-microchip fa-3x mb-3"></i>
                <h3>Welcome to CryptoCypher Automation System</h3>
                <p>Select a campus area from the navigation to begin exploring the 64th-century automation platform.</p>
                <div class="matrix-alert matrix-alert-warning">
                    <strong>Getting Started:</strong><br>
                    Choose from Admin Hub, Client Portal, or other campus areas in the left navigation.
                </div>
            </div>
        `;
    }
}

// Channel tree management
class ChannelTree {
    constructor() {
        this.channels = null;
        this.activeChannel = null;
    }

    async init() {
        try {
            await this.loadChannels();
            this.setupEventListeners();
        } catch (error) {
            console.error('Failed to initialize channel tree:', error);
            this.showChannelError(error.message);
        }
    }

    async loadChannels() {
        try {
            const response = await fetch('/api/channels');
            const data = await response.json();
            
            if (data.error) {
                // Handle "not configured" responses gracefully
                this.showChannelNotConfigured(data.message);
                return;
            }
            
            this.channels = data;
            this.renderChannelTree();
        } catch (error) {
            console.error('Channel loading error:', error);
            this.showChannelError(error.message);
        }
    }

    renderChannelTree() {
        const treeContainer = document.querySelector('.channel-tree');
        if (!treeContainer) return;

        if (!this.channels || !this.channels.groups) {
            this.showChannelError('Channel data not available');
            return;
        }

        treeContainer.innerHTML = '';

        this.channels.groups.forEach(group => {
            const groupDiv = document.createElement('div');
            groupDiv.className = 'channel-group';
            
            const groupHeader = document.createElement('div');
            groupHeader.className = 'channel-group-header';
            groupHeader.textContent = group.name;
            groupHeader.dataset.group = group.id;
            
            const channelList = document.createElement('ul');
            channelList.className = 'channel-list';
            
            if (group.channels && group.channels.length > 0) {
                group.channels.forEach(channel => {
                    const channelItem = document.createElement('li');
                    channelItem.className = 'channel-item';
                    channelItem.dataset.channel = channel.id;
                    channelItem.innerHTML = `
                        ${channel.name}
                        <span class="channel-status ${channel.status || 'offline'}"></span>
                    `;
                    channelList.appendChild(channelItem);
                });
            }
            
            groupDiv.appendChild(groupHeader);
            groupDiv.appendChild(channelList);
            treeContainer.appendChild(groupDiv);
        });
    }

    showChannelNotConfigured(message) {
        const treeContainer = document.querySelector('.channel-tree');
        if (!treeContainer) return;

        treeContainer.innerHTML = `
            <div class="matrix-alert matrix-alert-warning">
                <i class="fas fa-broadcast-tower"></i>
                <strong>Configuration Required:</strong><br>
                ${message}
            </div>
        `;
    }

    showChannelError(message) {
        const treeContainer = document.querySelector('.channel-tree');
        if (!treeContainer) return;

        treeContainer.innerHTML = `
            <div class="matrix-alert matrix-alert-error">
                <strong>Channel Tree Error:</strong><br>
                ${message}
            </div>
        `;
    }

    setupEventListeners() {
        // Group expand/collapse
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('channel-group-header')) {
                const header = e.target;
                const channelList = header.nextElementSibling;
                
                header.classList.toggle('expanded');
                channelList.classList.toggle('expanded');
            }
        });

        // Channel selection
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('channel-item')) {
                const channelId = e.target.dataset.channel;
                this.selectChannel(channelId);
            }
        });
    }

    selectChannel(channelId) {
        // Remove active class from all channels
        document.querySelectorAll('.channel-item').forEach(item => {
            item.classList.remove('active');
        });
        
        // Add active class to selected channel
        const activeChannel = document.querySelector(`[data-channel="${channelId}"]`);
        if (activeChannel) {
            activeChannel.classList.add('active');
            this.activeChannel = channelId;
            
            // Load channel content
            this.loadChannelContent(channelId);
        }
    }

    async loadChannelContent(channelId) {
        try {
            const response = await fetch(`/api/channel-data/${channelId}`);
            const channelData = await response.json();
            
            if (channelData.error) {
                this.showChannelContentNotConfigured(channelId, channelData.message);
            } else {
                this.displayChannelData(channelData);
            }
            
        } catch (error) {
            console.error(`Failed to load channel ${channelId}:`, error);
            this.showChannelContentError(channelId, error.message);
        }
    }

    displayChannelData(data) {
        const contentBody = document.querySelector('.content-body');
        if (!contentBody) return;

        contentBody.innerHTML = `
            <div class="matrix-card">
                <div class="matrix-card-header">Channel: ${data.name || 'Unknown'}</div>
                <div class="matrix-terminal">${JSON.stringify(data, null, 2)}</div>
            </div>
        `;
    }

    showChannelContentNotConfigured(channelId, message) {
        const contentBody = document.querySelector('.content-body');
        if (!contentBody) return;

        contentBody.innerHTML = `
            <div class="layout-empty">
                <i class="fas fa-broadcast-tower fa-3x mb-3"></i>
                <h3>Channel Configuration Required</h3>
                <p>${message}</p>
                <p><strong>Channel ID:</strong> ${channelId}</p>
                <div class="matrix-alert matrix-alert-warning">
                    Configure external automation services to enable channel data.
                </div>
            </div>
        `;
    }

    showChannelContentError(channelId, message) {
        const contentBody = document.querySelector('.content-body');
        if (!contentBody) return;

        contentBody.innerHTML = `
            <div class="layout-error">
                <h3>Channel Data Unavailable</h3>
                <p>${message}</p>
                <p><strong>Channel ID:</strong> ${channelId}</p>
            </div>
        `;
    }
}

// Initialize campus navigation when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    const campusNav = new CampusNavigation();
    const channelTree = new ChannelTree();
    
    campusNav.init();
    channelTree.init();
    
    // Store instances globally for access from other scripts
    window.campusNav = campusNav;
    window.channelTree = channelTree;
});
