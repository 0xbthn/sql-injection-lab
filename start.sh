#!/bin/bash

# SQL Injection Lab - Hızlı Başlangıç Scripti
echo "🚀 SQL Injection Lab Başlatılıyor..."

# Docker'ın kurulu olup olmadığını kontrol et
if ! command -v docker &> /dev/null; then
    echo "❌ Docker kurulu değil!"
    echo "🐳 Docker kurulumu için: ./install_docker.sh"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose kurulu değil!"
    echo "🐳 Docker kurulumu için: ./install_docker.sh"
    exit 1
fi

echo "✅ Docker ve Docker Compose kurulu"

# Eski container'ları temizle
echo "🧹 Eski container'lar temizleniyor..."
docker-compose down -v

# Yeni container'ı build et ve başlat
echo "🔨 Container build ediliyor ve başlatılıyor..."
docker-compose up --build -d

# Container'ın başlamasını bekle
echo "⏳ Container başlatılıyor..."
sleep 10

# Durumu kontrol et
if docker-compose ps | grep -q "Up"; then
    echo "✅ SQL Injection Lab başarıyla başlatıldı!"
    echo ""
    echo "🌐 Uygulamaya erişim:"
    echo "   http://localhost:8000"
    echo ""
    echo "📚 SQL Injection Türleri:"
    echo "   Boolean-based: http://localhost:8000/sqli1/login/"
    echo "   Union-based:   http://localhost:8000/sqli2/search/"
    echo "   Error-based:   http://localhost:8000/sqli3/login/"
    echo ""
    echo "🛑 Durdurmak için: docker-compose down"
    echo "📊 Logları görmek için: docker-compose logs -f"
else
    echo "❌ Container başlatılamadı!"
    echo "📊 Hata logları:"
    docker-compose logs
fi 