#!/bin/bash

# SQL Injection Lab - Docker Kurulum Scripti
echo "🐳 Docker Kurulum Scripti Başlatılıyor..."

# Sistem güncellemesi
echo "📦 Sistem güncelleniyor..."
sudo apt update

# Eski Docker sürümlerini kaldır
echo "🧹 Eski Docker sürümleri kaldırılıyor..."
sudo apt remove -y docker docker-engine docker.io containerd runc

# Gerekli paketleri yükle
echo "📥 Gerekli paketler yükleniyor..."
sudo apt install -y \
    apt-transport-https \
    ca-certificates \
    curl \
    gnupg \
    lsb-release

# Docker GPG anahtarını ekle
echo "🔑 Docker GPG anahtarı ekleniyor..."
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

# Docker repository'sini ekle
echo "📚 Docker repository'si ekleniyor..."
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Docker'ı yükle
echo "🐳 Docker yükleniyor..."
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

# Kullanıcıyı docker grubuna ekle
echo "👤 Kullanıcı docker grubuna ekleniyor..."
sudo usermod -aG docker $USER

# Docker servisini başlat
echo "🚀 Docker servisi başlatılıyor..."
sudo systemctl start docker
sudo systemctl enable docker

# Docker Compose'u yükle
echo "📋 Docker Compose yükleniyor..."
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

echo "✅ Docker kurulumu tamamlandı!"
echo "🔄 Sistemi yeniden başlatmanız gerekebilir: sudo reboot"
echo ""
echo "🐳 Docker'ı test etmek için:"
echo "   docker --version"
echo "   docker-compose --version"
echo ""
echo "🚀 SQL Injection Lab'ı başlatmak için:"
echo "   docker-compose up --build" 