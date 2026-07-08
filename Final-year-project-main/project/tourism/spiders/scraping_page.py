import scrapy
import urllib.request
import os
import shutil


class Getting_urls(scrapy.Spider):
    name="urls_spider"
    start_urls = ['https://wttc.org/Research/Economic-Impact']

    def parse(self, response):

        page= response.css('.country-region-item-container')
        if os.path.exists(os.path.join(os.getcwd(),'files')):
            dir=os.path.join(os.getcwd(),'files')
            shutil.rmtree(dir)

        os.mkdir(os.path.join(os.getcwd(),'files'))
        with open("urls_file.txt",'w') as f_writer:
            if not bool(page):
                f_writer.write("page not found")
            else:
                for file_url in page.css('.country-region-item'):
                    url_object = file_url.css('a::attr(href)').get()
                    f_writer.write(url_object)
                    f_writer.write('\n')
                    file_num=str(url_object).split('/')[8]
                    path=os.path.join(os.getcwd(),'files')
                    urllib.request.urlretrieve(url_object, os.path.join(path, file_num + '.pdf'))






























