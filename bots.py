#!/usr/bin/env python3
"""
🚀 BOT MULTI-PLATEFORMES V2.0 - VERSION BOOSTÉE
Facebook + Instagram avec 17 domaines et 120+ thèmes
"""

import os
import json
import requests
import random
import time
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from huggingface_hub import InferenceClient  
from PIL import Image                       

# Configuration
load_dotenv()

class Config:
    """Configuration globale du bot"""
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    FACEBOOK_PAGE_ID = os.getenv("FACEBOOK_PAGE_ID")
    FACEBOOK_ACCESS_TOKEN = os.getenv("FACEBOOK_ACCESS_TOKEN")
    HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_TOKEN")
    
    # Instagram
    INSTAGRAM_BUSINESS_ACCOUNT_ID = os.getenv("INSTAGRAM_BUSINESS_ACCOUNT_ID")
    INSTAGRAM_ACCESS_TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN")
    
    # Site info
    YOUR_SITE_URL = os.getenv("YOUR_SITE_URL", "http://localhost")
    YOUR_SITE_NAME = os.getenv("YOUR_SITE_NAME", "TechBot V2")
    
    # Modèle
    MODEL = os.getenv("MODEL", "meta-llama/llama-3.3-8b-instruct:free")
    
    # 🎨 STYLES DE CONTENU VARIÉS
    CONTENT_STYLES = [
        {
            "name": "question_provocante",
            "intro": "🤔 Question du jour :",
            "structure": "question + facts + call_to_action"
        },
        {
            "name": "facts_choquants",
            "intro": "😱 Saviez-vous que",
            "structure": "shocking_intro + explanation + impact"
        },
        {
            "name": "comparaison",
            "intro": "⚡ 2020 vs 2025 :",
            "structure": "before + after + evolution"
        },
        {
            "name": "prediction",
            "intro": "🔮 En 2030,",
            "structure": "prediction + current_state + implications"
        },
        {
            "name": "debunk",
            "intro": "❌ MYTHE vs ✅ RÉALITÉ",
            "structure": "myth + reality + explanation"
        },
        {
            "name": "breaking_news",
            "intro": "🔥 BREAKING :",
            "structure": "news + context + significance"
        }
    ]
    
    # 🎯 17 DOMAINES ÉTENDUS AVEC 120+ THÈMES
    THEMES = {
        "defense_aerospatiale": [
            "Hypersonique : missiles à Mach 10+",
            "Drones kamikazes autonomes Switchblade",
            "Satellites militaires IA de surveillance",
            "Lasers anti-drones haute puissance",
            "Jets de 6ème génération sans pilote",
            "Essaims de drones coordonnés par IA",
            "Boucliers électromagnétiques actifs",
            "Stations spatiales militaires orbitales"
        ],
        
        "cyber_warfare": [
            "IA offensive détectant failles 0-day",
            "Quantum cryptography inviolable",
            "Deep fake weaponisé désinformation",
            "Backdoors hardware indétectables",
            "Ransomware autonome auto-évolutif",
            "Cyber-armes biologiques hybrides",
            "Network warfare 5G/6G nouvelle génération"
        ],
        
        "robotique_combat": [
            "Robots Boston Dynamics armés Spot",
            "Exosquelettes militaires augmentés",
            "Tanks autonomes sans équipage",
            "Sous-marins robots furtifs IA",
            "Robots démineurs ultra-précis",
            "Systèmes anti-drones autonomes",
            "Androïdes de combat humanoïdes"
        ],
        
        "biotech_avancee": [
            "CRISPR : édition génétique personnalisée",
            "Organes imprimés 3D bio-compatibles",
            "Nanorobots injectables anti-cancer",
            "Virus modifiés thérapeutiques ciblés",
            "Cellules souches pluripotentes",
            "Thérapie génique anti-vieillissement",
            "Bio-impression de peau humaine",
            "ADN synthétique programmable"
        ],
        
        "neurotechnologies": [
            "Neuralink : cerveau connecté au cloud",
            "Prothèses bioniques contrôle pensée",
            "Stimulation cérébrale profonde IA",
            "Interfaces cerveau-ordinateur sans fil",
            "Thérapie Alzheimer ondes magnétiques",
            "Rêves lucides contrôlés tech",
            "Augmentation cognitive implants",
            "Télépathie artificielle possible"
        ],
        
        "medecine_precision": [
            "IA diagnostic surpasse médecins",
            "Chirurgie robotique Da Vinci autonome",
            "Pilules intelligentes à capteurs",
            "Scans corporels complets 10 secondes",
            "Tests sanguins par simple souffle",
            "Prédiction maladies 10 ans avance",
            "Jumeaux numériques tests médicaux"
        ],
        
        "ia_generative": [
            "GPT-5 : vers l'AGI générale ?",
            "IA créant films Hollywood complets",
            "Musique IA indiscernable humains",
            "Code auto-généré description vocale",
            "IA architecte designer de villes",
            "Avatars IA influenceurs virtuels",
            "IA découvrant nouveaux médicaments",
            "Art IA vendant millions dollars"
        ],
        
        "vision_computer": [
            "Reconnaissance faciale 99.9% précise",
            "IA détectant cancers invisibles œil",
            "Voitures autonomes niveau 5 complet",
            "Drones livreurs navigation urbaine",
            "Caméras prédisant crimes avant action",
            "IA restaurant photos floues en 4K",
            "Détection émotions temps réel"
        ],
        
        "ia_quantique": [
            "Ordinateurs quantiques 1000 qubits",
            "IA quantique résolvant protéines",
            "Cryptographie post-quantique sécurisée",
            "Simulations moléculaires quantiques",
            "IA quantique finance ultra-rapide",
            "Réseaux neuronaux quantiques",
            "Téléportation quantique information"
        ],
        
        "conquete_spatiale": [
            "Starship : Mars en 2030 réaliste ?",
            "Stations spatiales privées touristiques",
            "Mines astéroïdes trillions dollars",
            "Propulsion nucléaire pour Mars",
            "Télescopes détectant vie extraterrestre",
            "Ascenseur spatial câble carbone",
            "Bases lunaires permanentes habitées",
            "Vols suborbitaux tourisme spatial"
        ],
        
        "satellites_constellations": [
            "Starlink : 40000 satellites internet",
            "Cubesats IA surveillance temps réel",
            "GPS nouvelle génération cm-précis",
            "Satellites nettoyeurs de débris",
            "Internet spatial laser 1000x rapide",
            "Satellites météo prédiction parfaite",
            "Constellation militaire hypersonique"
        ],
        
        "energie_fusion": [
            "Fusion nucléaire ITER enfin viable ?",
            "Mini-réacteurs modulaires SMR",
            "Tokamaks confinement magnétique",
            "Fusion compression laser NIF",
            "Énergie infinie sans déchets radioactifs",
            "Stellarators supraconducteurs",
            "Fusion aneutronique bore-hydrogène"
        ],
        
        "technologies_vertes": [
            "Batteries solides 1000km autonomie",
            "Panneaux pérovskite 40% rendement",
            "Éoliennes offshore géantes flottantes",
            "Capture CO2 directe dans air",
            "Hydrogène vert production massive",
            "Biocarburants algues 3ème génération",
            "Stockage énergie gravitationnel"
        ],
        
        "vehicules_autonomes": [
            "Tesla FSD vraiment autonome 2025 ?",
            "Waymo robotaxis sans conducteur",
            "Camions autonomes convois intelligents",
            "Taxis volants eVTOL urbains",
            "Hyperloop 1200 km/h sous vide",
            "Voitures communicantes V2X sécurité",
            "Trains maglev 600 km/h Chine"
        ],
        
        "aeronautique_future": [
            "Avions électriques zero émission",
            "Jets supersoniques silencieux",
            "Drones cargo livraison longue distance",
            "Ailes volantes BWB ultra-efficaces",
            "Biocarburant aviation SAF 80% CO2",
            "Aviation hydrogène Airbus ZEROe",
            "Supersonique commercial revival"
        ],
        
        "semiconducteurs": [
            "Puces 2nm transistors atomiques",
            "Photonique : puces optiques lumière",
            "Neuromorphic chips cerveau artificiel",
            "Graphène remplaçant silicium",
            "Puces quantiques supraconductrices",
            "3D stacking 100 couches circuits",
            "RISC-V open source révolution"
        ],
        
        "iot_smart_cities": [
            "Villes 100% connectées 5G/6G",
            "Capteurs pollution temps réel",
            "Éclairage urbain intelligent adaptatif",
            "Parking autonome recherche place",
            "Gestion déchets capteurs remplissage",
            "Réseau électrique intelligent V2G",
            "Jumeaux numériques villes complètes"
        ]
    }
    
    # 🎭 HOOKS ÉMOTIONNELS
    EMOTIONAL_HOOKS = [
        "🔥 BREAKING",
        "⚠️ ATTENTION",
        "🚨 ALERTE TECH",
        "💡 RÉVÉLATION",
        "🤯 INCROYABLE",
        "⚡ EXCLUSIF",
        "🎯 À SAVOIR",
        "🔮 FUTUR",
        "❌ STOP",
        "✨ INNOVATION"
    ]
    
    # 📊 CALL-TO-ACTIONS
    CALL_TO_ACTIONS = [
        "Qu'en pensez-vous ? 💭",
        "Prêt pour cette révolution ? 🚀",
        "Votre avis en commentaire ! 👇",
        "Partagez si surpris ! 🔄",
        "Impressionné ? Réagissez ! ⚡",
        "Débattons ensemble ! 💬",
        "Tag quelqu'un ! 👥",
        "Futur proche ou lointain ? 🤔",
        "Votez : Pour ou Contre ? 📊",
        "Sauvegardez ! 🔖"
    ]
    
    # 🎨 STYLES IMAGES PAR DOMAINE
    IMAGE_STYLES = {
        "defense_aerospatiale": "cinematic military tech, dramatic lighting, high-tech weaponry",
        "cyber_warfare": "cyberpunk aesthetic, neon blue matrix, digital networks, hacker terminal",
        "biotech_avancee": "biomedical lab, DNA helix, molecular structures, scientific",
        "ia_generative": "neural networks, digital brain, glowing circuits, AI visualization",
        "conquete_spatiale": "space exploration, spacecraft, cosmic background, planets",
        "energie_fusion": "fusion reactor, plasma chamber, high energy physics",
        "vehicules_autonomes": "autonomous vehicle, futuristic car, smart city background",
        "default": "futuristic technology, innovation, modern design, professional"
    }


class PublicationScheduler:
    """Planificateur intelligent anti-répétition"""
    
    def __init__(self, history_file="scheduler_data.json"):
        self.history_file = history_file
        self.recent_posts = []
        self.domain_frequency = {}
        self.theme_frequency = {}
        self.load_data()
    
    def load_data(self):
        """Charge les données de fréquence"""
        if Path(self.history_file).exists():
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.recent_posts = data.get('recent', [])
                    self.domain_frequency = data.get('domains', {})
                    self.theme_frequency = data.get('themes', {})
            except:
                pass
    
    def save_data(self):
        """Sauvegarde les données"""
        try:
            data = {
                'recent': self.recent_posts,
                'domains': self.domain_frequency,
                'themes': self.theme_frequency
            }
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"⚠️ Erreur sauvegarde scheduler: {e}")
    
    def get_optimal_combo(self):
        """Choisit la meilleure combinaison domaine/thème"""
        all_domains = list(Config.THEMES.keys())
        
        # Pondération inverse de la fréquence
        weights = []
        for domain in all_domains:
            freq = self.domain_frequency.get(domain, 0)
            weight = max(1, 20 - freq)  # Plus rare = plus probable
            weights.append(weight)
        
        # Choisir domaine pondéré
        domain = random.choices(all_domains, weights=weights)[0]
        
        # Choisir thème peu utilisé dans ce domaine
        themes = Config.THEMES[domain]
        theme_weights = []
        for theme in themes:
            key = f"{domain}:{theme}"
            freq = self.theme_frequency.get(key, 0)
            theme_weights.append(max(1, 10 - freq))
        
        theme = random.choices(themes, weights=theme_weights)[0]
        
        # Vérifier doublons récents
        combo = f"{domain}:{theme}"
        max_attempts = 20
        attempt = 0
        
        while combo in self.recent_posts[-5:] and attempt < max_attempts:
            domain = random.choices(all_domains, weights=weights)[0]
            themes = Config.THEMES[domain]
            theme = random.choice(themes)
            combo = f"{domain}:{theme}"
            attempt += 1
        
        # Enregistrer
        self.recent_posts.append(combo)
        if len(self.recent_posts) > 30:
            self.recent_posts.pop(0)
        
        self.domain_frequency[domain] = self.domain_frequency.get(domain, 0) + 1
        self.theme_frequency[combo] = self.theme_frequency.get(combo, 0) + 1
        
        self.save_data()
        
        return domain, theme
    
    def reset_frequency(self):
        """Reset périodique pour équilibrer"""
        self.domain_frequency = {}
        self.theme_frequency = {}
        self.save_data()
        print("✅ Fréquences réinitialisées")
    
    def show_stats(self):
        """Affiche les statistiques d'utilisation"""
        print("\n📊 STATISTIQUES D'UTILISATION")
        print("=" * 50)
        
        if self.domain_frequency:
            print("\n🎯 TOP DOMAINES UTILISÉS:")
            sorted_domains = sorted(self.domain_frequency.items(), 
                                   key=lambda x: x[1], reverse=True)
            for domain, count in sorted_domains[:5]:
                print(f"   {domain}: {count} fois")
        
        print(f"\n📝 Dernières publications: {len(self.recent_posts)}")
        print(f"🔄 Total combinaisons possibles: {sum(len(t) for t in Config.THEMES.values())}")


class EnhancedContentGenerator:
    """Générateur de contenu avec styles variés"""
    
    def __init__(self):
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=Config.OPENROUTER_API_KEY,
        )
        self.headers = {
            "HTTP-Referer": Config.YOUR_SITE_URL,
            "X-Title": Config.YOUR_SITE_NAME,
        }
    
    def generate_text(self, domain, theme):
        """Génère un texte avec style aléatoire"""
        style = random.choice(Config.CONTENT_STYLES)
        hook = random.choice(Config.EMOTIONAL_HOOKS)
        cta = random.choice(Config.CALL_TO_ACTIONS)
        
        prompt = f"""Crée un post viral pour réseaux sociaux sur: "{theme}"

DOMAINE: {domain}
STYLE: {style['name']} - {style['structure']}
ACCROCHE: Commence par "{hook}"
CLÔTURE: Termine par "{cta}"

CONTRAINTES STRICTES:
- Maximum 220 caractères (crucial pour Twitter)
- Ton: expert mais accessible, captivant
- 1-2 emojis max (pertinents uniquement)
- Pas de hashtags dans le texte principal
- 1 fait technique précis et surprenant
- Vocabulaire varié, évite les clichés

IMPORTANT: Sois original, créatif et engageant !

Exemple de structure {style['name']}:
{style['intro']} [FAIT SURPRENANT] → [EXPLICATION COURTE] → {cta}"""

        try:
            print(f"  📡 Style: {style['name']}")
            response = self.client.chat.completions.create(
                extra_headers=self.headers,
                model=Config.MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "Expert en contenu viral tech. Crée des posts engageants, courts et percutants."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.85,
                max_tokens=180
            )
            
            if response.choices and response.choices[0].message.content:
                result = response.choices[0].message.content.strip()
                # Nettoyer
                result = result.replace('"', '').replace('**', '')
                print(f"  ✅ Texte généré ({len(result)} car.)")
                return result
            else:
                return f"{hook} : {theme} 🚀 {cta}"
                
        except Exception as e:
            print(f"❌ Erreur génération: {e}")
            return f"{hook} : {theme} ! {cta}"
    
    def generate_image_prompt(self, domain, theme, text):
        """Génère un prompt image optimisé en anglais"""
        style = Config.IMAGE_STYLES.get(domain, Config.IMAGE_STYLES['default'])
        
        prompt = f"""Create a stunning professional illustration of: {theme}

DOMAIN: {domain}
CONTEXT: {text[:100]}
STYLE: {style}

TECHNICAL REQUIREMENTS:
- Ultra high quality 4K resolution
- Professional digital art
- Dramatic cinematic lighting
- Vibrant color palette (blue, cyan, purple accents)
- Clean composition, rule of thirds
- Sharp focus, intricate details
- No text, no watermarks, no logos
- Modern futuristic aesthetic
- Social media optimized

MOOD: Innovative, cutting-edge, inspiring, professional

Important: Generate only the image description in English, no explanations."""

        try:
            response = self.client.chat.completions.create(
                extra_headers=self.headers,
                model=Config.MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "Expert prompt engineer for AI image generation. Create detailed, technical prompts in English only."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=200
            )
            
            result = response.choices[0].message.content.strip()
            print(f"  🎨 Prompt image généré")
            return result
            
        except Exception as e:
            print(f"⚠️ Erreur prompt image: {e}")
            return f"Professional illustration of {theme}, {style}, high quality, no text"


class ImageGenerator:
    """Générateur d'images Hugging Face (V3 - API Providers)"""
    
    def __init__(self):
        self.token = Config.HUGGINGFACE_TOKEN
        if not self.token:
            print("  ❌ Token Hugging Face manquant")
            self.client = None
            return
            
        self.client = InferenceClient(token=self.token)
        
        # Nouveaux modèles recommandés pour le Text-to-Image
        self.models = [
            "runwayml/stable-diffusion-v1-5",
            "stabilityai/stable-diffusion-2-1",
            "stabilityai/stable-diffusion-2-1",
            "ByteDance/SDXL-Lightning",
            "black-forest-labs/FLUX.1-dev",
            "Qwen/Qwen-Image",
            "runwayml/stable-diffusion-v1-5"
        ]
        random.shuffle(self.models) # Mélanger pour ne pas toujours taper sur le même
    
    def generate_image(self, prompt):
        """Génère une image avec le nouveau InferenceClient"""
        if not self.client:
            print("  ❌ Client Hugging Face non initialisé (token manquant ?)")
            return None
        
        enhanced_prompt = self._enhance_prompt(prompt)
        print(f"  🎨 Prompt optimisé: {enhanced_prompt[:100]}...")
        
        for model in self.models:
            print(f"  🎨 Essai {model.split('/')[-1]}...")
            try:
                # L'appel API est maintenant un simple appel de fonction
                # 'image_pil' est un objet PIL.Image
                image_pil = self.client.text_to_image(
                    prompt=enhanced_prompt,
                    model=model,
                    negative_prompt="low quality, blurry, text, watermark, signature",
                    width=1024,
                    height=1024,
                    num_inference_steps=20
                )
                
                if image_pil:
                    timestamp = int(time.time())
                    image_path = f"post_image_{timestamp}.png"
                    
                    # Sauvegarder l'image
                    image_pil.save(image_path, "PNG")
                    
                    if os.path.getsize(image_path) > 1000:
                        print(f"    ✅ Image créée avec succès")
                        return image_path
                    else:
                        print(f"    ❌ Image vide ou corrompue")
                        os.remove(image_path)
                
            except Exception as e:
                # Gérer les erreurs de l'API (ex: modèle non dispo, timeout, etc.)
                error_message = str(e)
                if "rate limit" in error_message.lower():
                    print(f"    ⚠️ Rate limit, attente de 60s...")
                    time.sleep(60)
                elif "currently loading" in error_message.lower():
                    print(f"    ⏳ Modèle en chargement, attente de 30s...")
                    time.sleep(30)
                else:
                    print(f"    ❌ Erreur {model.split('/')[-1]}: {error_message[:150]}")
        
        print("  ❌ Échec génération image sur tous les modèles")
        return None

    def _enhance_prompt(self, prompt):
        """Améliore le prompt pour de meilleurs résultats"""
        enhancements = [
            "masterpiece, best quality, high resolution, 4K, detailed",
            "professional photography, sharp focus, cinematic lighting",
            "trending on artstation, unreal engine, octane render"
        ]
        
        enhanced = f"{prompt}, {random.choice(enhancements)}"
        return enhanced[:1000]  # Limite de caractères
    


class FacebookPublisher:
    """Publication Facebook"""
    
    @staticmethod
    def publish_post(text, image_path=None):
        """Publie sur Facebook"""
        if image_path and os.path.exists(image_path):
            return FacebookPublisher._publish_with_image(text, image_path)
        else:
            return FacebookPublisher._publish_text_only(text)
    
    @staticmethod
    def _publish_text_only(text):
        """Post texte seul"""
        url = f"https://graph.facebook.com/v18.0/{Config.FACEBOOK_PAGE_ID}/feed"
        
        params = {
            "message": text,
            "access_token": Config.FACEBOOK_ACCESS_TOKEN,
            "privacy": '{"value":"EVERYONE"}',
            "published": "true"
        }
        
        try:
            response = requests.post(url, params=params, timeout=30)
            
            if response.status_code == 200:
                post_data = response.json()
                print(f"  ✅ Facebook: Post publié")
                return post_data.get('id')
            else:
                print(f"  ❌ Facebook: Erreur {response.status_code}")
                return None
                
        except Exception as e:
            print(f"  ❌ Facebook: {e}")
            return None
    
    @staticmethod
    def _publish_with_image(text, image_path):
        """Post avec image"""
        url = f"https://graph.facebook.com/v18.0/{Config.FACEBOOK_PAGE_ID}/photos"
        
        try:
            optimized = FacebookPublisher._optimize_image(image_path)
            
            with open(optimized, 'rb') as img:
                files = {'source': img}
                data = {
                    'message': text,
                    'access_token': Config.FACEBOOK_ACCESS_TOKEN,
                    'published': 'true',
                    'privacy': '{"value":"EVERYONE"}'
                }
                
                response = requests.post(url, files=files, data=data, timeout=60)
            
            if optimized != image_path:
                os.remove(optimized)
            
            if response.status_code == 200:
                print(f"  ✅ Facebook: Post avec image publié")
                return response.json().get('id')
            else:
                print(f"  ❌ Facebook: Erreur {response.status_code}")
                return None
                
        except Exception as e:
            print(f"  ❌ Facebook: {e}")
            return None
    
    @staticmethod
    def _optimize_image(image_path):
        """Optimise l'image"""
        try:
            from PIL import Image
            
            with Image.open(image_path) as img:
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                if img.size[0] > 2048 or img.size[1] > 2048:
                    img.thumbnail((2048, 2048), Image.Resampling.LANCZOS)
                
                optimized = image_path.replace('.png', '_opt.jpg')
                img.save(optimized, 'JPEG', quality=85, optimize=True)
                return optimized
        except:
            return image_path


class InstagramPublisher:
    """Publication Instagram"""
    
    @staticmethod
    def check_account():
        """Vérifie compte Instagram"""
        if not Config.INSTAGRAM_BUSINESS_ACCOUNT_ID:
            return False
        
        url = f"https://graph.facebook.com/v18.0/{Config.INSTAGRAM_BUSINESS_ACCOUNT_ID}"
        params = {
            "fields": "username",
            "access_token": Config.INSTAGRAM_ACCESS_TOKEN
        }
        
        try:
            response = requests.get(url, params=params)
            return response.status_code == 200
        except:
            return False
    
    @staticmethod
    def publish_photo(caption, image_path):
        """Publie photo Instagram"""
        if not InstagramPublisher.check_account():
            print("  ❌ Instagram: Compte non configuré")
            return None
        
        if not os.path.exists(image_path):
            print("  ❌ Instagram: Image introuvable")
            return None
        
        try:
            # Optimiser
            optimized = InstagramPublisher._optimize_image(image_path)
            
            # Upload Facebook
            image_url = InstagramPublisher._upload_to_facebook(optimized)
            if not image_url:
                return None
            
            # Nettoyer
            if optimized != image_path:
                os.remove(optimized)
            
            # Créer conteneur
            container_id = InstagramPublisher._create_container(image_url, caption)
            if not container_id:
                return None
            
            # Attendre + publier
            time.sleep(5)
            return InstagramPublisher._publish_container(container_id)
            
        except Exception as e:
            print(f"  ❌ Instagram: {e}")
            return None
    
    @staticmethod
    def _upload_to_facebook(image_path):
        """Upload image sur Facebook"""
        url = f"https://graph.facebook.com/v18.0/{Config.FACEBOOK_PAGE_ID}/photos"
        
        try:
            with open(image_path, 'rb') as img:
                files = {'source': img}
                data = {
                    'published': 'false',
                    'access_token': Config.FACEBOOK_ACCESS_TOKEN
                }
                response = requests.post(url, files=files, data=data, timeout=60)
            
            if response.status_code == 200:
                photo_id = response.json().get('id')
                
                # Récupérer URL
                photo_url = f"https://graph.facebook.com/v18.0/{photo_id}"
                params = {
                    'fields': 'images',
                    'access_token': Config.FACEBOOK_ACCESS_TOKEN
                }
                
                photo_resp = requests.get(photo_url, params=params)
                if photo_resp.status_code == 200:
                    images = photo_resp.json().get('images', [])
                    if images:
                        return images[0].get('source')
            return None
        except:
            return None
    
    @staticmethod
    def _create_container(image_url, caption):
        """Crée conteneur média"""
        url = f"https://graph.facebook.com/v18.0/{Config.INSTAGRAM_BUSINESS_ACCOUNT_ID}/media"
        
        data = {
            'image_url': image_url,
            'caption': caption,
            'access_token': Config.INSTAGRAM_ACCESS_TOKEN
        }
        
        try:
            response = requests.post(url, data=data, timeout=60)
            if response.status_code == 200:
                return response.json().get('id')
            return None
        except:
            return None
    
    @staticmethod
    def _publish_container(container_id):
        """Publie le conteneur"""
        url = f"https://graph.facebook.com/v18.0/{Config.INSTAGRAM_BUSINESS_ACCOUNT_ID}/media_publish"
        
        data = {
            'creation_id': container_id,
            'access_token': Config.INSTAGRAM_ACCESS_TOKEN
        }
        
        try:
            response = requests.post(url, data=data, timeout=30)
            if response.status_code == 200:
                print(f"  ✅ Instagram: Post publié")
                return response.json().get('id')
            else:
                print(f"  ❌ Instagram: Erreur {response.status_code}")
                return None
        except Exception as e:
            print(f"  ❌ Instagram: {e}")
            return None
    
    @staticmethod
    def _optimize_image(image_path):
        """Optimise pour Instagram"""
        try:
            from PIL import Image
            
            with Image.open(image_path) as img:
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                # Carré 1080x1080
                size = 1080
                if img.size[0] != img.size[1]:
                    square = Image.new('RGB', (size, size), (255, 255, 255))
                    square.paste(img, ((size - img.size[0]) // 2, (size - img.size[1]) // 2))
                    img = square
                else:
                    img.thumbnail((size, size), Image.Resampling.LANCZOS)
                
                optimized = image_path.replace('.png', '_insta.jpg')
                img.save(optimized, 'JPEG', quality=90, optimize=True)
                return optimized
        except:
            return image_path
    
    @staticmethod
    def format_caption(text, domain):
        """Formate légende Instagram avec hashtags"""
        clean_text = text.replace('"', '').replace('**', '')
        
        hashtags = InstagramPublisher._get_hashtags(domain)
        caption = f"{clean_text}\n\n{hashtags}"
        
        return caption[:2200]
    
    @staticmethod
    def _get_hashtags(domain):
        """Génère hashtags pertinents"""
        hashtag_map = {
            "defense_aerospatiale": "#DefenseTech #Aerospace #MilitaryTech #Innovation",
            "cyber_warfare": "#CyberSecurity #InfoSec #CyberDefense #Hacking",
            "biotech_avancee": "#Biotech #CRISPR #Genetics #BioInnovation",
            "ia_generative": "#AI #ArtificialIntelligence #GenerativeAI #MachineLearning",
            "conquete_spatiale": "#Space #SpaceX #Astronomy #SpaceExploration",
            "energie_fusion": "#FusionEnergy #CleanEnergy #GreenTech #Sustainability",
            "vehicules_autonomes": "#AutonomousVehicles #SelfDriving #Tesla #FutureMobility",
            "neurotechnologies": "#Neurotech #BrainTech #Neuroscience #BCI",
            "ia_quantique": "#QuantumComputing #QuantumAI #QC #FutureTech",
            "semiconducteurs": "#Semiconductors #Chips #Hardware #Electronics"
        }
        
        specific = hashtag_map.get(domain, "#Technology #Innovation #Tech")
        base = "#Future #Science #Engineering #TechNews"
        
        return f"{specific} {base}"


class PerformanceAnalyzer:
    """Analyse les performances des posts"""
    
    def __init__(self, history_file="performance_data.json"):
        self.history_file = history_file
        self.performance_db = {}
        self.load_data()
    
    def load_data(self):
        """Charge les données de performance"""
        if Path(self.history_file).exists():
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    self.performance_db = json.load(f)
            except:
                pass
    
    def save_data(self):
        """Sauvegarde les données"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.performance_db, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"⚠️ Erreur sauvegarde analytics: {e}")
    
    def record_performance(self, domain, theme, platform, post_id):
        """Enregistre une publication"""
        key = f"{domain}:{theme}"
        if key not in self.performance_db:
            self.performance_db[key] = {
                'publications': [],
                'total_engagement': 0,
                'avg_engagement': 0
            }
        
        self.performance_db[key]['publications'].append({
            'platform': platform,
            'post_id': post_id,
            'timestamp': datetime.now().isoformat(),
            'engagement': 0
        })
        
        self.save_data()
    
    def update_engagement(self, post_id, engagement_count):
        """Met à jour l'engagement d'un post"""
        for key, data in self.performance_db.items():
            for pub in data['publications']:
                if pub['post_id'] == post_id:
                    pub['engagement'] = engagement_count
                    
                    # Recalculer moyenne
                    total = sum(p['engagement'] for p in data['publications'])
                    data['total_engagement'] = total
                    data['avg_engagement'] = total / len(data['publications'])
                    
                    self.save_data()
                    return True
        return False
    
    def get_best_themes(self, top_n=10):
        """Retourne les meilleurs thèmes"""
        sorted_themes = sorted(
            self.performance_db.items(),
            key=lambda x: x[1]['avg_engagement'],
            reverse=True
        )
        return sorted_themes[:top_n]
    
    def suggest_next_post(self):
        """Suggère le prochain post basé sur performances"""
        best = self.get_best_themes(5)
        if best and len(best) > 0:
            selected = random.choice(best)
            domain, theme = selected[0].split(":", 1)
            return domain, theme
        return None, None
    
    def show_top_performers(self):
        """Affiche les meilleurs performers"""
        print("\n🏆 TOP 10 THÈMES PERFORMANTS")
        print("=" * 60)
        
        best = self.get_best_themes(10)
        
        if not best:
            print("❌ Aucune donnée disponible")
            return
        
        for i, (key, data) in enumerate(best, 1):
            domain, theme = key.split(":", 1)
            avg = data['avg_engagement']
            count = len(data['publications'])
            print(f"{i}. {theme[:40]}")
            print(f"   📊 Engagement moyen: {avg:.1f}")
            print(f"   📝 Publications: {count}")
            print()


class AutoBot:
    """Bot orchestrateur V2.0"""
    
    def __init__(self):
        self.content_gen = EnhancedContentGenerator()
        self.image_gen = ImageGenerator()
        self.scheduler = PublicationScheduler()
        self.analyzer = PerformanceAnalyzer()
        self.history_file = "publication_history.json"
        self.load_history()
    
    def load_history(self):
        """Charge l'historique"""
        if Path(self.history_file).exists():
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    self.history = json.load(f)
            except:
                self.history = []
        else:
            self.history = []
    
    def save_history(self):
        """Sauvegarde l'historique"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"⚠️ Erreur sauvegarde: {e}")
    
    def publish_smart(self, platforms=['facebook', 'instagram']):
        """Publication intelligente avec sélection optimale"""
        print("\n🤖 PUBLICATION INTELLIGENTE")
        print("=" * 50)
        
        # Sélection optimale
        domain, theme = self.scheduler.get_optimal_combo()
        
        print(f"🎯 Sélection: {domain}")
        print(f"📌 Thème: {theme}")
        
        return self.publish(domain, theme, platforms)
    
    def publish(self, domain, theme, platforms=['facebook', 'instagram']):
        """Publie sur plusieurs plateformes"""
        print(f"\n🚀 PUBLICATION MULTI-PLATEFORMES")
        print(f"🎯 {domain.upper()}")
        print(f"📝 {theme}")
        print("=" * 50)
        
        # Générer contenu
        print("\n📝 Génération du contenu...")
        text = self.content_gen.generate_text(domain, theme)
        
        if not text:
            print("❌ Échec génération texte")
            return None
        
        print(f"✅ Texte: {len(text)} caractères")
        print(f"📄 Aperçu: {text[:100]}...")
        
        # Générer image
        print("\n🎨 Génération de l'image...")
        image_prompt = self.content_gen.generate_image_prompt(domain, theme, text)
        image_path = None
        
        if image_prompt:
            image_path = self.image_gen.generate_image(image_prompt)
            if image_path:
                print(f"✅ Image générée: {image_path}")
            else:
                print("❌ Échec génération d'image")
        
        results = {}
        
        # Publication Facebook
        if 'facebook' in platforms:
            print("\n📘 FACEBOOK:")
            fb_id = FacebookPublisher.publish_post(text, image_path)
            results['facebook'] = fb_id
            
            if fb_id:
                self.analyzer.record_performance(domain, theme, 'facebook', fb_id)
        
        # Publication Instagram
        if 'instagram' in platforms and image_path:
            print("\n📷 INSTAGRAM:")
            insta_caption = InstagramPublisher.format_caption(text, domain)
            insta_id = InstagramPublisher.publish_photo(insta_caption, image_path)
            results['instagram'] = insta_id
            
            if insta_id:
                self.analyzer.record_performance(domain, theme, 'instagram', insta_id)
        
        # Nettoyage
        if image_path and os.path.exists(image_path):
            try:
                os.remove(image_path)
                print(f"🧹 Image temporaire supprimée")
            except:
                pass
        
        # Historique
        pub_data = {
            "domain": domain,
            "theme": theme,
            "text": text,
            "image_generated": bool(image_path),
            "platforms": results,
            "timestamp": datetime.now().isoformat(),
            "style": "auto"
        }
        
        self.history.append(pub_data)
        self.save_history()
        
        # Résumé
        successful = sum(1 for r in results.values() if r)
        total = len([p for p in platforms if p != 'instagram' or image_path])
        
        print(f"\n{'='*50}")
        print(f"📊 RÉSULTATS: {successful}/{total} plateformes")
        print(f"{'='*50}")
        
        for platform, result in results.items():
            emoji = "✅" if result else "❌"
            status = "SUCCÈS" if result else "ÉCHEC"
            print(f"{emoji} {platform.upper():<12} : {status}")
            if result:
                print(f"   ID: {result}")
        
        if successful > 0:
            print(f"\n🎉 Publication réussie sur {successful} plateforme(s) !")
            return results
        else:
            print("\n❌ Échec total de la publication")
            return None
    
    def show_stats(self, post_id):
        """Affiche les stats d'un post Facebook"""
        print(f"\n📊 STATISTIQUES: {post_id}")
        print("=" * 50)
        
        url = f"https://graph.facebook.com/{post_id}"
        params = {
            "fields": "likes.summary(true),comments.summary(true),shares",
            "access_token": Config.FACEBOOK_ACCESS_TOKEN
        }
        
        try:
            response = requests.get(url, params=params)
            
            if response.status_code == 200:
                stats = response.json()
                likes = stats.get('likes', {}).get('summary', {}).get('total_count', 0)
                comments = stats.get('comments', {}).get('summary', {}).get('total_count', 0)
                shares_data = stats.get('shares', {})
                shares = shares_data.get('count', 0) if isinstance(shares_data, dict) else shares_data or 0
                
                total = likes + comments + shares
                
                print(f"""
👍 LIKES:         {likes}
💬 COMMENTAIRES:  {comments}
🔄 PARTAGES:      {shares}
{'─'*50}
📈 ENGAGEMENT:    {total} interactions
""")
                
                # Mettre à jour analytics
                self.analyzer.update_engagement(post_id, total)
                
                # Score d'engagement
                if total > 100:
                    score = "🔥 VIRAL"
                elif total > 50:
                    score = "⚡ EXCELLENT"
                elif total > 20:
                    score = "✅ BON"
                else:
                    score = "📊 MOYEN"
                
                print(f"🎯 Score: {score}")
                
            else:
                print(f"❌ Erreur: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Erreur: {e}")
    
    def show_history(self, limit=10):
        """Affiche l'historique"""
        if not self.history:
            print("\n📭 Historique vide")
            return
        
        print(f"\n📋 HISTORIQUE ({len(self.history)} publications)")
        print("=" * 60)
        
        for i, post in enumerate(reversed(self.history[-limit:]), 1):
            print(f"\n{i}. {post['domain'].upper()}")
            print(f"   📝 {post['theme'][:50]}")
            print(f"   📅 {post['timestamp'][:16]}")
            print(f"   🖼️  Image: {'✅' if post.get('image_generated') else '❌'}")
            
            platforms = post.get('platforms', {})
            success = sum(1 for r in platforms.values() if r)
            print(f"   🌐 Plateformes: {success}/{len(platforms)} ✅")
            
            for platform, pid in platforms.items():
                if pid:
                    print(f"      • {platform}: {pid}")
    
    def show_dashboard(self):
        """Affiche le dashboard complet"""
        print("\n" + "="*60)
        print("📊 DASHBOARD BOT V2.0")
        print("="*60)
        
        # Stats générales
        total_pubs = len(self.history)
        recent = self.history[-7:] if len(self.history) >= 7 else self.history
        
        print(f"\n📈 STATISTIQUES GÉNÉRALES:")
        print(f"   • Publications totales: {total_pubs}")
        print(f"   • Publications (7 derniers jours): {len(recent)}")
        
        # Domaines les plus utilisés
        domain_counts = {}
        for pub in self.history:
            domain = pub['domain']
            domain_counts[domain] = domain_counts.get(domain, 0) + 1
        
        if domain_counts:
            print(f"\n🎯 TOP 5 DOMAINES:")
            sorted_domains = sorted(domain_counts.items(), key=lambda x: x[1], reverse=True)
            for domain, count in sorted_domains[:5]:
                print(f"   • {domain}: {count} posts")
        
        # Plateformes
        platform_success = {'facebook': 0, 'instagram': 0}
        for pub in self.history:
            for platform, pid in pub.get('platforms', {}).items():
                if pid:
                    platform_success[platform] = platform_success.get(platform, 0) + 1
        
        print(f"\n🌐 SUCCÈS PAR PLATEFORME:")
        for platform, count in platform_success.items():
            print(f"   • {platform.capitalize()}: {count} posts réussis")
        
        # Stats scheduler
        print(f"\n📅 SCHEDULER:")
        self.scheduler.show_stats()
        
        print("\n" + "="*60)


def recommend_posting_time():
    """Recommande le meilleur moment"""
    now = datetime.now()
    hour = now.hour
    weekday = now.weekday()
    is_weekend = weekday >= 5
    
    print(f"\n⏰ ANALYSE HORAIRE")
    print(f"📅 {now.strftime('%A %d %B %Y - %H:%M')}")
    print("─" * 40)
    
    if is_weekend:
        if 9 <= hour < 12:
            score = "🟢 EXCELLENT"
            reason = "Weekend matin - audience active"
        elif 14 <= hour < 17:
            score = "🟡 BON"
            reason = "Weekend après-midi - bon moment"
        else:
            score = "🔴 FAIBLE"
            reason = "Hors créneaux optimaux weekend"
    else:
        if 8 <= hour < 10:
            score = "🟢 EXCELLENT"
            reason = "Rush hour matin - trajet travail"
        elif 12 <= hour < 14:
            score = "🟡 BON"
            reason = "Pause déjeuner"
        elif 18 <= hour < 21:
            score = "🟢 EXCELLENT"
            reason = "Rush hour soir - retour travail"
        else:
            score = "🔴 FAIBLE"
            reason = "Hors créneaux optimaux"
    
    print(f"Score: {score}")
    print(f"Raison: {reason}")
    print("─" * 40)
    
    # Prochains créneaux
    print("\n📅 PROCHAINS CRÉNEAUX OPTIMAUX:")
    if is_weekend:
        print("   • Demain 09:00-12:00")
        print("   • Demain 14:00-17:00")
    else:
        print("   • Demain 08:00-10:00 (Rush matin)")
        print("   • Demain 12:00-14:00 (Déjeuner)")
        print("   • Demain 18:00-21:00 (Rush soir)")


def main_menu():
    """Menu principal"""
    total_themes = sum(len(themes) for themes in Config.THEMES.values())
    insta_status = '✅' if Config.INSTAGRAM_BUSINESS_ACCOUNT_ID else '❌'
    
    print(f"""
╔════════════════════════════════════════════════╗
║      🤖 BOT MULTI-PLATEFORMES V2.0 🚀        ║
║        Facebook + Instagram Boosté            ║
╚════════════════════════════════════════════════╝

📊 CAPACITÉS:
  • {len(Config.THEMES)} domaines technologiques
  • {total_themes} thèmes uniques
  • {len(Config.CONTENT_STYLES)} styles de contenu
  • {total_themes * len(Config.CONTENT_STYLES)} combinaisons possibles

🔧 STATUT:
  • OpenAI Router:  ✅ Actif
  • Hugging Face:   ✅ Actif
  • Facebook API:   ✅ Actif
  • Instagram API:  {insta_status} {'Actif' if insta_status == '✅' else 'Inactif'}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 🎲 Publication AUTO (sélection intelligente)
2. 🎯 Choisir domaine + thème manuellement
3. 📊 Voir les stats d'un post
4. 📋 Historique des publications
5. 🏆 Top performers (meilleurs thèmes)
6. 📈 Dashboard complet
7. ⏰ Analyse du meilleur moment
8. 🔄 Reset fréquences (équilibrage)
9. ⚙️  Test configuration Instagram
0. 🚪 Quitter

""")


def domain_menu():
    """Menu sélection domaines"""
    domains = list(Config.THEMES.keys())
    
    print("\n🎯 DOMAINES DISPONIBLES:")
    print("=" * 50)
    for i, domain in enumerate(domains, 1):
        theme_count = len(Config.THEMES[domain])
        print(f"  {i:2}. {domain:<25} ({theme_count} thèmes)")
    
    return domains


def main():
    """Fonction principale"""
    # Vérifications
    if not Config.OPENROUTER_API_KEY:
        print("❌ OPENROUTER_API_KEY manquante")
        return
    
    if not Config.FACEBOOK_PAGE_ID or not Config.FACEBOOK_ACCESS_TOKEN:
        print("❌ Configuration Facebook incomplète")
        return
    
    print(f"""
🔧 CONFIGURATION
{'─'*50}
✅ Modèle: {Config.MODEL}
✅ Site: {Config.YOUR_SITE_NAME}
{'✅' if Config.HUGGINGFACE_TOKEN else '❌'} Images: {'Activées' if Config.HUGGINGFACE_TOKEN else 'Désactivées'}
{'✅' if Config.INSTAGRAM_BUSINESS_ACCOUNT_ID else '❌'} Instagram: {'Configuré' if Config.INSTAGRAM_BUSINESS_ACCOUNT_ID else 'Non configuré'}
{'─'*50}
""")
    
    bot = AutoBot()
    
    try:
        while True:
            main_menu()
            choice = input("🎮 Votre choix: ").strip()
            
            if choice == "1":
                # Publication auto intelligente
                bot.publish_smart(platforms=['facebook', 'instagram'])
            
            elif choice == "2":
                # Sélection manuelle
                domains = domain_menu()
                try:
                    domain_idx = int(input(f"\n🎯 Domaine (1-{len(domains)}): "))
                    if 1 <= domain_idx <= len(domains):
                        domain = domains[domain_idx - 1]
                        
                        print(f"\n📌 THÈMES ({domain}):")
                        themes = Config.THEMES[domain]
                        for i, theme in enumerate(themes, 1):
                            print(f"  {i:2}. {theme}")
                        
                        theme_idx = int(input(f"\n📝 Thème (1-{len(themes)}): "))
                        if 1 <= theme_idx <= len(themes):
                            theme = themes[theme_idx - 1]
                            
                            print("\n🌐 PLATEFORMES:")
                            print("  1. Facebook uniquement")
                            print("  2. Instagram uniquement")
                            print("  3. Les deux")
                            
                            plat_choice = input("\n🎯 Choix (1-3): ").strip()
                            
                            if plat_choice == "1":
                                platforms = ['facebook']
                            elif plat_choice == "2":
                                platforms = ['instagram']
                            else:
                                platforms = ['facebook', 'instagram']
                            
                            bot.publish(domain, theme, platforms)
                except ValueError:
                    print("❌ Entrée invalide")
            
            elif choice == "3":
                # Stats post
                post_id = input("📝 ID du post Facebook: ").strip()
                if post_id:
                    bot.show_stats(post_id)
            
            elif choice == "4":
                # Historique
                bot.show_history(15)
            
            elif choice == "5":
                # Top performers
                bot.analyzer.show_top_performers()
            
            elif choice == "6":
                # Dashboard
                bot.show_dashboard()
            
            elif choice == "7":
                # Analyse horaire
                recommend_posting_time()
            
            elif choice == "8":
                # Reset fréquences
                confirm = input("⚠️  Reset toutes les fréquences ? (oui/non): ")
                if confirm.lower() in ['oui', 'o', 'yes', 'y']:
                    bot.scheduler.reset_frequency()
            
            elif choice == "9":
                # Test Instagram
                if InstagramPublisher.check_account():
                    print("✅ Instagram configuré et accessible")
                else:
                    print("❌ Problème configuration Instagram")
            
            elif choice == "0":
                print("\n👋 Au revoir ! À bientôt 🤖\n")
                break
            
            else:
                print("❌ Choix invalide")
            
            # Pause
            if choice in ["1", "2"]:
                input("\n⏸  Appuyez sur Entrée pour continuer...")
    
    except KeyboardInterrupt:
        print("\n\n🛑 Bot arrêté par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur critique: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()